#include <bits/stdc++.h>
using namespace std;

// Design in brief
// ---------------
// - Each metric keeps (event time, value) sorted by event time, so any window is a suffix found
//   by binary search. Queries only read: a short window must not remove anything.
// - Retention is the one thing that deletes. Every access goes through held, which first drops
//   what has expired, so expiry can be lazy without anyone being able to tell.
// - Ids for recordUnique are kept apart from the events, so they outlive them.

class MetricTracker {
    using Event = pair<int, int>; // (event time, value)

    unordered_map<string, vector<Event>> events; // each vector is sorted by event time
    unordered_map<string, int> retention;
    unordered_set<string> seenIds;

    // -- helpers ------------------------------------------------------------------------
    // The first event that happened after `time`. Only the time is compared: a plain
    // upper_bound(..., Event{time, value}) would compare the values as well.
    static vector<Event>::const_iterator firstAfter(const vector<Event>& list, int time) {
        return upper_bound(list.begin(), list.end(), time,
                           [](int wanted, const Event& event) { return wanted < event.first; });
    }

    // The metric's events that still exist at `now`, oldest first. A reference, so nothing is
    // copied, and const, so callers can only read it.
    const vector<Event>& held(const string& metric, int now) {
        // Returned for an unknown metric. It is static because returning a reference to an
        // ordinary local would leave the caller with a dangling one. (And events[metric] would
        // add an empty metric every time somebody asks about an unknown one.)
        static const vector<Event> NONE;
        auto it = events.find(metric);
        if (it == events.end()) return NONE;
        vector<Event>& list = it->second;
        auto keep = retention.find(metric);
        if (keep != retention.end()) {
            // Retention is exclusive at the cutoff: discard events at or before now - keep.
            // Since the list is sorted, binary search finds the expired prefix in one step.
            list.erase(list.begin(), firstAfter(list, now - keep->second));
        }
        return list;
    }

    vector<int> values(const string& metric, int now, int window) {
        const vector<Event>& list = held(metric, now);
        vector<int> found;
        // The query window is (now - window, now]; exclude an event exactly on its left edge.
        for (auto it = firstAfter(list, now - window); it != list.end(); ++it) {
            found.push_back(it->second);
        }
        return found;
    }

    void insert(const string& metric, int eventTime, int value) {
        // Inserting after every event at or before eventTime keeps the order when a late event
        // belongs in the middle. An event that happens now goes at the end.
        vector<Event>& list = events[metric]; // here the empty vector for a new metric is wanted
        list.insert(firstAfter(list, eventTime), Event{eventTime, value});
    }

public:
    MetricTracker() {
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Record an event now; return how many events are held for the metric.
    int record(int timestamp, string metric, int value) {
        insert(metric, timestamp, value);
        return held(metric, timestamp).size();
    }

    // Return how many of the metric's events are in the window.
    int count(int timestamp, string metric, int window) {
        return values(metric, timestamp, window).size();
    }

    // Return the mean value in the window, rounded down, or nullopt if it is empty.
    optional<int> average(int timestamp, string metric, int window) {
        vector<int> found = values(metric, timestamp, window);
        if (found.empty()) return nullopt;
        // 0LL makes the sum 64-bit: accumulate adds in the type of its starting value, and three
        // values of 10^9 already overflow an int. The mean itself fits.
        long long sum = accumulate(found.begin(), found.end(), 0LL);
        // Integer division drops the fraction, which rounds down because values are never negative.
        return (int)(sum / (long long)found.size());
    }

    // -- Level 2 ------------------------------------------------------------------------
    // Return the smallest value in the window, or nullopt if it is empty.
    optional<int> minimum(int timestamp, string metric, int window) {
        vector<int> found = values(metric, timestamp, window);
        if (found.empty()) return nullopt; // min_element then returns end(), which has no value
        return *min_element(found.begin(), found.end());
    }

    // Return the largest value in the window, or nullopt if it is empty.
    optional<int> maximum(int timestamp, string metric, int window) {
        vector<int> found = values(metric, timestamp, window);
        if (found.empty()) return nullopt;
        return *max_element(found.begin(), found.end());
    }

    // Return up to n busiest metrics as "api(3), db(1)", most events first, then name.
    string topMetrics(int timestamp, int n, int window) {
        vector<pair<int, string>> ranked; // (-total, name): sorts by total descending, then name
        // Dropping expired events shortens a metric's vector but doesn't add or remove any map
        // entry, so it is safe while looping over the map.
        for (const auto& [metric, list] : events) {
            int total = values(metric, timestamp, window).size();
            if (total > 0) ranked.emplace_back(-total, metric);
        }
        sort(ranked.begin(), ranked.end());
        string out;
        for (int i = 0; i < min<int>(n, ranked.size()); i++) {
            if (i > 0) out += ", ";
            out += ranked[i].second + "(" + to_string(-ranked[i].first) + ")";
        }
        return out;
    }

    // -- Level 3 ------------------------------------------------------------------------
    // Return the nearest-rank pth percentile in the window, or nullopt.
    optional<int> percentile(int timestamp, string metric, int window, int p) {
        vector<int> found = values(metric, timestamp, window); // our own copy, safe to sort
        if (found.empty() || p < 1 || p > 100) return nullopt;
        sort(found.begin(), found.end());
        int rank = (p * (int)found.size() + 99) / 100; // p * k / 100 rounded up, without doubles
        return found[rank - 1]; // ranks count from 1
    }

    // Record an event that happened at eventTime; return false if it can't be kept.
    bool recordAt(int timestamp, string metric, int eventTime, int value) {
        auto keep = retention.find(metric);
        // Reject future events and events that would be expired immediately on the next read.
        if (eventTime > timestamp) return false;
        if (keep != retention.end() && eventTime <= timestamp - keep->second) return false;
        insert(metric, eventTime, value);
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Discard events once they are retention old; return false if retention <= 0.
    bool setRetention(int timestamp, string metric, int retention) {
        if (retention <= 0) return false;
        // Apply the OLD setting up to now first: what expired under it must not come back
        // just because the new one is longer.
        held(metric, timestamp);
        this->retention[metric] = retention; // `this->`: the parameter hides the member
        held(metric, timestamp);
        return true;
    }

    // Record an event unless eventId was already used; return whether it was recorded.
    bool recordUnique(int timestamp, string eventId, string metric, int value) {
        // Keep ids independently of retained events: expiry must not make an id reusable.
        // insert's `second` is false if the id was already there.
        if (!seenIds.insert(eventId).second) return false;
        record(timestamp, metric, value);
        return true;
    }
};
