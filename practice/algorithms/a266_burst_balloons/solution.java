import java.util.*;

class Solution {
    public int maxCoins(int[] nums) {
        // Pad the row with a 1 at each end: a missing neighbor counts as 1, and the padding
        // balloons are never burst, so every real balloon always has two neighbors.
        int n = nums.length + 2;
        int[] vals = new int[n];
        vals[0] = 1;
        vals[n - 1] = 1;
        System.arraycopy(nums, 0, vals, 1, nums.length);

        // best[left][right] = the most coins from bursting every balloon strictly between left
        // and right, while those two are still there. Java zeroes the table, which is right for
        // adjacent positions: nothing lies between them.
        int[][] best = new int[n][n];

        // Choose the balloon k that bursts LAST between left and right: until then it is a wall,
        // so its two sides are independent, and when it bursts its neighbors are left and right.
        // Both sides are shorter intervals, so fill by gap = right - left, shortest first.
        // The largest answer is about 3 * 10^8 (300 bursts of at most 100^3), so int is enough.
        for (int gap = 2; gap < n; gap++) {
            for (int left = 0; left + gap < n; left++) {
                int right = left + gap;
                int ends = vals[left] * vals[right];
                int most = 0;
                for (int k = left + 1; k < right; k++) {
                    most = Math.max(most, best[left][k] + best[k][right] + ends * vals[k]);
                }
                best[left][right] = most;
            }
        }
        return best[0][n - 1]; // the whole row lies between the two padding balloons
    }
}
