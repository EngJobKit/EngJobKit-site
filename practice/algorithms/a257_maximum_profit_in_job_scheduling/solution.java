import java.util.*;

class Solution {
    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int n = startTime.length;
        // Sort the jobs by end time. Then the jobs that a job can follow (those that end by the
        // time it starts) are always a prefix of the sorted order.
        int[][] jobs = new int[n][];
        for (int i = 0; i < n; i++) {
            jobs[i] = new int[] {startTime[i], endTime[i], profit[i]};
        }
        Arrays.sort(jobs, (a, b) -> Integer.compare(a[1], b[1]));
        int[] ends = new int[n];
        for (int i = 0; i < n; i++) {
            ends[i] = jobs[i][1];
        }

        // best[i] = the most profit from the first i jobs in this order (best[0] = 0). The i-th
        // job is either skipped (best[i - 1]) or taken: its profit plus best[k], where the first
        // k jobs are the ones that end by its start. The total is at most 5 * 10^4 * 10^4 =
        // 5 * 10^8, so int is enough.
        int[] best = new int[n + 1];
        for (int i = 0; i < n; i++) {
            int k = countEndsAtMost(ends, jobs[i][0]);
            best[i + 1] = Math.max(best[i], jobs[i][2] + best[k]);
        }
        return best[n];
    }

    // The number of ends <= time, by binary search on the sorted ends (an upper bound). A job that
    // ends exactly when the next one starts counts, because touching jobs don't overlap.
    private int countEndsAtMost(int[] ends, int time) {
        int lo = 0, hi = ends.length; // the answer is in [lo, hi]
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (ends[mid] <= time) {
                lo = mid + 1; // ends[mid] fits, so the count is more than mid
            } else {
                hi = mid; // ends[mid] is too late, and so is every end after it
            }
        }
        return lo;
    }
}
