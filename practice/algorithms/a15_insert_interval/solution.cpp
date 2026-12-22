#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
        // The list is sorted and overlap-free, so the intervals before newInterval, the ones
        // overlapping it and the ones after it form three runs in that order. One index walks
        // through them: O(n), no sorting.
        vector<vector<int>> out;
        int i = 0, n = intervals.size();
        // The merged interval, in locals: newInterval is a reference to the caller's vector.
        int start = newInterval[0], end = newInterval[1];

        // 1. Before: ends before the new interval starts (strictly: touching means merging).
        while (i < n && intervals[i][1] < start) {
            out.push_back(intervals[i]);
            i++;
        }

        // 2. Overlapping: starts at or before the merged interval ends. Absorb it.
        while (i < n && intervals[i][0] <= end) {
            start = min(start, intervals[i][0]);
            end = max(end, intervals[i][1]);
            i++;
        }
        out.push_back({start, end});  // added even when nothing overlapped

        // 3. After: starts after the merged interval ends. The input's intervals don't touch,
        // so none of these can overlap it, even though its end may have grown.
        out.insert(out.end(), intervals.begin() + i, intervals.end());
        return out;
    }
};
