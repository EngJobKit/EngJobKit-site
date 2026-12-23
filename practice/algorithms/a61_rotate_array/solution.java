import java.util.*;

class Solution {
    public void rotate(int[] nums, int k) {
        int n = nums.length;
        k %= n;  // rotating by n changes nothing, and k can be far larger than n
        // Rotating right by k turns [A | B] (B = the last k elements) into [B | A]. Reversing the
        // whole array puts both blocks in place but backwards; reversing each block fixes that.
        reverse(nums, 0, n - 1);
        reverse(nums, 0, k - 1);
        reverse(nums, k, n - 1);
    }

    // Reverse nums[lo..hi] in place (nothing happens when lo >= hi).
    private void reverse(int[] nums, int lo, int hi) {
        while (lo < hi) {
            int t = nums[lo];
            nums[lo++] = nums[hi];
            nums[hi--] = t;
        }
    }
}
