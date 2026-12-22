import java.util.*;

class Solution {
    public int[][] insert(int[][] intervals, int[] newInterval) {
        // The list is sorted and overlap-free, so the intervals before newInterval, the ones
        // overlapping it and the ones after it form three runs in that order. One index walks
        // through them: O(n), no sorting.
        List<int[]> out = new ArrayList<>(); // a list, because the final length isn't known yet
        int i = 0, n = intervals.length;
        // The merged interval, in locals: writing to newInterval would change the caller's array.
        int start = newInterval[0], end = newInterval[1];

        // 1. Before: ends before the new interval starts (strictly: touching means merging).
        while (i < n && intervals[i][1] < start) {
            out.add(intervals[i]);
            i++;
        }

        // 2. Overlapping: starts at or before the merged interval ends. Absorb it.
        while (i < n && intervals[i][0] <= end) {
            start = Math.min(start, intervals[i][0]);
            end = Math.max(end, intervals[i][1]);
            i++;
        }
        out.add(new int[] {start, end}); // added even when nothing overlapped

        // 3. After: starts after the merged interval ends. The input's intervals don't touch,
        // so none of these can overlap it, even though its end may have grown.
        while (i < n) {
            out.add(intervals[i]);
            i++;
        }
        return out.toArray(new int[0][]);
    }
}
