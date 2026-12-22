#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        // Sorted by start, the intervals that merge together sit next to each other, so a single
        // left-to-right pass can merge them. Sort a copy: intervals is a reference, and sorting it
        // would reorder the caller's vector.
        vector<vector<int>> byStart = intervals;
        // The comparator takes its arguments by const reference (by value, every comparison would
        // copy two vectors) and must be strict: with <= the sort is undefined behaviour.
        sort(byStart.begin(), byStart.end(),
             [](const vector<int>& a, const vector<int>& b) { return a[0] < b[0]; });

        vector<vector<int>> merged;
        for (const vector<int>& interval : byStart) {
            int start = interval[0], end = interval[1];
            // empty() is checked first: back() on an empty vector is undefined behaviour.
            if (!merged.empty() && start <= merged.back()[1]) {
                // It overlaps or touches the last merged interval: extend that interval. Take the
                // max: an interval nested inside the last one must not shorten it. The start never
                // changes, since nothing later starts earlier.
                merged.back()[1] = max(merged.back()[1], end);
            } else {
                // A gap: every later interval starts at `start` or after, so none can reach back
                // into the last merged interval. Start a new one.
                merged.push_back({start, end});
            }
        }
        return merged;
    }
};
