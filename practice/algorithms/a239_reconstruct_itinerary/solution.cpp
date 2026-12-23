#include <bits/stdc++.h>
using namespace std;

class Solution {
    // targets[a] lists the destinations of the unused tickets out of a, sorted in reverse so the
    // alphabetically smallest is at the back, ready for pop_back(). Repeats stay as repeats.
    unordered_map<string, vector<string>> targets;
    vector<string> route;

    void visit(const string& airport) {
        // Keep leaving by the smallest unused ticket; each call returns only when its walk is stuck.
        vector<string>& out = targets[airport];
        while (!out.empty()) {
            string next = out.back();  // copy: pop_back destroys the element
            out.pop_back();
            visit(next);
        }
        // Every ticket out of here is used: this airport comes after everything still to be added,
        // so appending in post-order builds the route from the end.
        route.push_back(airport);
    }

public:
    vector<string> findItinerary(vector<vector<string>>& tickets) {
        vector<vector<string>> sorted = tickets;
        sort(sorted.rbegin(), sorted.rend());
        for (const vector<string>& t : sorted) targets[t[0]].push_back(t[1]);
        visit("JFK");
        reverse(route.begin(), route.end());  // the route was built backwards
        return route;
    }
};
