import java.util.*;

class Solution {
    public int minSubArrayLen(int target, int[] nums) {
        int n = nums.length;
        int best = n + 1; // longer than any real subarray means "none found yet"
        int total = 0; // the window's sum: at most 10^5 * 10^4 = 10^9, which fits in an int
        int left = 0;
        for (int right = 0; right < n; right++) {
            total += nums[right]; // grow: nums[right] enters the window
            // Shrink while the window still reaches target, recording each one. The numbers
            // are positive, so a later end never needs a start before left.
            while (total >= target) {
                best = Math.min(best, right - left + 1);
                total -= nums[left++]; // nums[left] leaves the window
            }
        }
        return best <= n ? best : 0;
    }
}
