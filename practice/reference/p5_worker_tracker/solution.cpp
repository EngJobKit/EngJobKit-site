#include <bits/stdc++.h>
using namespace std;

// Design in brief
// ---------------
// - A completed session is stored as a (start, end, position, compensation) copy, taken from
//   the worker when the session is closed. A promotion only ever applies while the worker is
//   OUT of a session, so those values equal the ones at the session's start. Promotions
//   therefore never need to rewrite history, and salary can read each session's own rate.
// - promote() only records a pending promotion. register_() applies it lazily, at the first
//   entry at or after its startTimestamp.
// - Double-time periods are kept merged and non-overlapping, so a session's bonus is a plain
//   sum of overlaps with no unit counted twice.

class WorkerTracker {
    // A completed session, with the position and pay in effect when it started. The position is
    // a copy, not a pointer to the worker's, which changes with a promotion.
    struct Session {
        int start;
        int end;
        string position;
        int compensation;
    };

    // A pending promotion is never edited, only applied (and cleared) or left alone.
    struct Promotion {
        string position;
        int compensation;
        int startTimestamp;
    };

    struct Worker {
        // The CURRENT position and pay. Past sessions keep their own copies.
        string position;
        int compensation;
        // Entry time of the current session; nullopt while out. An optional rather than an int
        // with a special value such as 0 or -1, which could be mistaken for a real time.
        optional<int> openSince = nullopt;
        optional<Promotion> pending = nullopt; // at most one scheduled promotion at a time
        vector<Session> sessions = {}; // completed sessions only

        int timeIn(const string& wanted) const {
            // Time spent in `wanted`, counted from completed sessions only. A worker who has since
            // been promoted away keeps the time they spent in their old position.
            int total = 0;
            for (const Session& s : sessions) {
                if (s.position == wanted) total += s.end - s.start;
            }
            return total;
        }
    };

    unordered_map<string, Worker> workers;
    vector<pair<int, int>> doublePeriods; // [start, end): sorted, merged, non-overlapping

    // -- helpers ------------------------------------------------------------------------
    // Length of the intersection of the half-open ranges [start, end) and [lo, hi).
    static int overlap(int start, int end, int lo, int hi) {
        // Disjoint ranges make the difference negative, so clamp it to 0.
        return max(0, min(end, hi) - max(start, lo));
    }

public:
    WorkerTracker() {
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Add a worker paid compensation per time unit; return false if the worker exists.
    bool addWorker(int timestamp, string workerId, string position, int compensation) {
        // emplace inserts only if the key is new, and `second` says whether it did.
        return workers.emplace(workerId, Worker{position, compensation}).second;
    }

    // Alternate between entering and leaving; return "registered" or "invalid_request".
    string register_(int timestamp, string workerId) {
        // find, not workers[workerId]: operator[] would add a blank worker for an unknown id.
        auto it = workers.find(workerId);
        if (it == workers.end()) return "invalid_request";
        Worker& worker = it->second; // a reference: changes to a copy would be lost
        // One method toggles the worker: out -> in on one call, in -> out on the next.
        // has_value() asks "is a session open?", which is also right for an entry at time 0.
        if (!worker.openSince.has_value()) { // entering: a due promotion applies first
            // `>=`: a promotion that starts exactly at this entry applies to this very session.
            if (worker.pending && timestamp >= worker.pending->startTimestamp) {
                worker.position = worker.pending->position;
                worker.compensation = worker.pending->compensation;
                worker.pending = nullopt;
            }
            worker.openSince = timestamp;
        } else { // leaving: store what was true when the session started
            // The promotion could not have been applied mid-session, so the worker's current
            // position and pay are still the ones from the session's start.
            worker.sessions.push_back(
                {*worker.openSince, timestamp, worker.position, worker.compensation});
            worker.openSince = nullopt;
        }
        return "registered";
    }

    // Return the total time across completed sessions, or nullopt for a missing worker.
    optional<int> get(int timestamp, string workerId) {
        auto it = workers.find(workerId);
        if (it == workers.end()) return nullopt;
        // Only completed sessions count: an open session adds nothing until the worker leaves.
        int total = 0;
        for (const Session& s : it->second.sessions) total += s.end - s.start;
        return total;
    }

    // -- Level 2 ------------------------------------------------------------------------
    // List the top n workers in position by time held in it, as "w1(20), w2(10)".
    string topNWorkers(int timestamp, int n, string position) {
        // Only workers whose CURRENT position matches are listed, but each one is ranked by the
        // time of the sessions they spent in that position (see Worker::timeIn). Workers with
        // 0 time are included.
        vector<pair<int, string>> ranked; // (-time, id): sorts by time descending, then id
        for (const auto& [workerId, worker] : workers) {
            if (worker.position != position) continue;
            ranked.emplace_back(-worker.timeIn(position), workerId);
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
    // Schedule a promotion from the first entry at or after startTimestamp.
    string promote(int timestamp, string workerId, string newPosition, int newCompensation,
                   int startTimestamp) {
        auto it = workers.find(workerId);
        // One pending promotion per worker: a second one is refused until register_() applies
        // the first.
        if (it == workers.end() || it->second.pending) return "invalid_request";
        // Only record it. Nothing about the worker changes until their next qualifying entry.
        it->second.pending = Promotion{newPosition, newCompensation, startTimestamp};
        return "success";
    }

    // Return pay for completed sessions inside [startTs, endTs), or nullopt if missing.
    optional<int> calcSalary(int timestamp, string workerId, int startTs, int endTs) {
        auto it = workers.find(workerId);
        if (it == workers.end()) return nullopt;
        int total = 0;
        for (const Session& s : it->second.sessions) {
            // Clip the session to the window. An empty result means no overlap at all.
            int lo = max(s.start, startTs), hi = min(s.end, endTs);
            if (lo >= hi) continue;
            // Double time pays each doubled unit twice: one extra copy of it. Measure the
            // overlap against the CLIPPED range, so double time outside the window is not paid.
            // The periods are merged and disjoint, so no unit is counted twice here.
            int doubled = 0;
            for (const auto& [from, to] : doublePeriods) doubled += overlap(lo, hi, from, to);
            // Pay at the session's own stored rate, not the worker's current one.
            total += (hi - lo + doubled) * s.compensation;
        }
        return total;
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Make every unit of time inside [startTs, endTs) pay double, for all workers.
    void setDoubleTime(int timestamp, int startTs, int endTs) {
        // Why merge: two overlapping double-time periods must not pay triple on the shared
        // part. Sort all periods by start, then fold: a period that starts at or before the end
        // of the previous one extends it; otherwise it begins a new one. (`<=` also joins
        // periods that merely touch, which changes no overlap length.)
        vector<pair<int, int>> periods = doublePeriods;
        periods.emplace_back(startTs, endTs);
        sort(periods.begin(), periods.end());
        vector<pair<int, int>> merged;
        for (const auto& [start, end] : periods) {
            // Check empty() first: back() on an empty vector is undefined behaviour.
            if (!merged.empty() && start <= merged.back().second) {
                // max, because the new period may lie entirely inside the previous one.
                merged.back().second = max(merged.back().second, end);
            } else {
                merged.emplace_back(start, end);
            }
        }
        doublePeriods = merged;
    }
};
