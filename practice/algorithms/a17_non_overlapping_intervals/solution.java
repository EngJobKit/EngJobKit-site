import java.util.*;

class Solution {
    public int eraseOverlapIntervals(int[][] intervals) {
        // Fewest removals = most intervals kept. Go in order of start, and whenever an interval
        // overlaps the one we're keeping, keep whichever of the two ends first.
        // clone copies only the outer array, which is enough to leave the caller's order alone.
        // comparingInt also avoids the (a, b) -> a[0] - b[0] habit, which overflows when the
        // values are far apart.
        int[][] byStart = intervals.clone();
        Arrays.sort(byStart, Comparator.comparingInt(interval -> interval[0]));

        int removed = 0;
        // The end of the last kept interval. Nothing is kept yet, and no start is below MIN_VALUE,
        // so the first interval is always kept.
        int prevEnd = Integer.MIN_VALUE;
        for (int[] interval : byStart) {
            int start = interval[0], end = interval[1];
            if (start < prevEnd) {
                // Overlap (strict: an interval starting exactly at prevEnd only touches). One
                // of the two must go. Everything later starts at or after both, so only the end
                // matters for the future, and the earlier end leaves the most room.
                removed++;
                prevEnd = Math.min(prevEnd, end);
            } else {
                prevEnd = end; // no overlap: keep it
            }
        }
        return removed;
    }
}
