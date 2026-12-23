import java.util.*;

class Solution {
    public int threeSumClosest(int[] nums, int target) {
        // The 3Sum walk: sort, fix the first number, and search the rest with two pointers. Each
        // move discards totals that can't be closer than the one just checked.
        int[] sorted = nums.clone(); // Arrays.sort works in place: leave the caller's array alone
        Arrays.sort(sorted);
        int n = sorted.length;
        // A real sum to start from. A sentinel like Integer.MAX_VALUE would overflow in
        // best - target when target is negative.
        int best = sorted[0] + sorted[1] + sorted[2];

        for (int i = 0; i < n - 2; i++) {
            int lo = i + 1, hi = n - 1;
            while (lo < hi) {
                int total = sorted[i] + sorted[lo] + sorted[hi];
                if (Math.abs(total - target) < Math.abs(best - target)) best = total;
                if (total < target) {
                    lo++; // every other partner of sorted[lo] makes the total smaller still
                } else if (total > target) {
                    hi--; // the mirror image: sorted[hi] is done for this i
                } else {
                    return total; // exactly on target: nothing can be closer
                }
            }
        }
        return best;
    }
}
