import java.util.*;

class Solution {
    public int[][] merge(int[][] intervals) {
        // Sorted by start, the intervals that merge together sit next to each other, so a single
        // left-to-right pass can merge them. clone copies only the outer array, which is enough
        // to leave the caller's order alone. comparingInt also avoids the (a, b) -> a[0] - b[0]
        // habit, which overflows when the values are far apart.
        int[][] byStart = intervals.clone();
        Arrays.sort(byStart, Comparator.comparingInt(interval -> interval[0]));

        List<int[]> merged = new ArrayList<>();
        for (int[] interval : byStart) {
            int start = interval[0], end = interval[1];
            int[] last = merged.isEmpty() ? null : merged.get(merged.size() - 1);
            if (last != null && start <= last[1]) {
                // It overlaps or touches the last merged interval: extend that interval. Take the
                // max: an interval nested inside the last one must not shorten it. The start never
                // changes, since nothing later starts earlier.
                last[1] = Math.max(last[1], end);
            } else {
                // A gap: every later interval starts at `start` or after, so none can reach back
                // into the last merged interval. Start a new one, in a new array: adding
                // `interval` itself would let the line above modify the caller's data.
                merged.add(new int[] {start, end});
            }
        }
        return merged.toArray(new int[0][]);
    }
}
