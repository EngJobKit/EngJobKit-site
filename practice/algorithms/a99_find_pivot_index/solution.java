import java.util.*;

class Solution {
    public int pivotIndex(int[] nums) {
        // The sum to the right of i is the total minus the left side minus nums[i], so one
        // running sum of the left side answers the question for every index.
        // int is wide enough: at most 2 * 10^4 values of size at most 1000.
        int total = 0;
        for (int x : nums) total += x;

        int left = 0; // sum of nums[0..i-1]
        for (int i = 0; i < nums.length; i++) {
            if (left == total - left - nums[i]) return i; // the first match is the leftmost
            left += nums[i]; // nums[i] joins the left side only after the check
        }
        return -1;
    }
}
