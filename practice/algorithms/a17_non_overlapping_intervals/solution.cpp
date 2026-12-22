#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int eraseOverlapIntervals(vector<vector<int>>& intervals) {
        // Fewest removals = most intervals kept. Go in order of start, and whenever an interval
        // overlaps the one we're keeping, keep whichever of the two ends first.
        // Sort a copy: intervals is a reference, and sorting it would reorder the caller's vector.
        vector<vector<int>> byStart = intervals;
        // The comparator takes its arguments by const reference (by value, every comparison would
        // copy two vectors) and must be strict: with <= the sort is undefined behaviour.
        sort(byStart.begin(), byStart.end(),
             [](const vector<int>& a, const vector<int>& b) { return a[0] < b[0]; });

        int removed = 0;
        // The end of the last kept interval. Nothing is kept yet, and no start is below INT_MIN,
        // so the first interval is always kept.
        int prevEnd = INT_MIN;
        for (const vector<int>& interval : byStart) {
            int start = interval[0], end = interval[1];
            if (start < prevEnd) {
                // Overlap (strict: an interval starting exactly at prevEnd only touches). One
                // of the two must go. Everything later starts at or after both, so only the end
                // matters for the future, and the earlier end leaves the most room.
                removed++;
                prevEnd = min(prevEnd, end);
            } else {
                prevEnd = end;  // no overlap: keep it
            }
        }
        return removed;
    }
};
