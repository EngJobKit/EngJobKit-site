#include <bits/stdc++.h>
using namespace std;

class TimeMap {
    // For each key, its (timestamp, value) pairs. Timestamps grow with every set call, so
    // appending keeps each key's list sorted by timestamp.
    unordered_map<string, vector<pair<int, string>>> history;

public:
    TimeMap() {}

    void set(string key, string value, int timestamp) {
        history[key].push_back({timestamp, value});
    }

    string get(string key, int timestamp) {
        auto it = history.find(key);
        if (it == history.end()) return "";
        const auto& entries = it->second;
        // The first entry with a timestamp after the one asked for.
        auto after = upper_bound(entries.begin(), entries.end(), timestamp,
                                 [](int t, const pair<int, string>& e) { return t < e.first; });
        // The entry just before it is the latest at or before the requested time, if any.
        return after == entries.begin() ? "" : prev(after)->second;
    }
};
