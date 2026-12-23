import java.util.*;

class Solution {
    public int maxSubArray(int[] nums) {
        // Kadane's algorithm. cur: the largest sum of a subarray ending at index i.
        // best: the largest anywhere. Start at nums[0], not 0: the subarray can't be empty.
        int best = nums[0], cur = nums[0];
        for (int i = 1; i < nums.length; i++) {
            // Extend the run ending at i - 1, or drop it (when it's negative) and start at i.
            cur = Math.max(nums[i], cur + nums[i]);
            best = Math.max(best, cur);
        }
        return best;
    }
}
