import java.util.*;

class Solution {
    public int maxProduct(int[] nums) {
        // For every end position, keep both the largest (hi) and the smallest (lo) product of a
        // subarray ending there. A negative number swaps them, so both are needed.
        // Start at nums[0], not at 1: the subarray can't be empty.
        // The problem guarantees every subarray product fits in an int, so no long is needed.
        int best = nums[0], hi = nums[0], lo = nums[0];
        for (int i = 1; i < nums.length; i++) {
            int x = nums[i];
            // x alone (a 0 resets everything), or x extending the subarray ending at i - 1.
            // Compute both from the old hi and lo before overwriting either.
            int a = hi * x, b = lo * x;
            hi = Math.max(x, Math.max(a, b));
            lo = Math.min(x, Math.min(a, b));
            best = Math.max(best, hi);
        }
        return best;
    }
}
