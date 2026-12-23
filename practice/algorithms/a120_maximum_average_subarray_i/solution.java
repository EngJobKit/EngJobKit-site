import java.util.*;

class Solution {
    public double findMaxAverage(int[] nums, int k) {
        // Every window has length k, so the largest average belongs to the largest sum.
        // Sums stay within 10^5 * 10^4 = 10^9 in absolute value, which fits in an int.
        int window = 0;
        for (int i = 0; i < k; i++) window += nums[i]; // the first window
        int best = window; // a real window, not 0: every sum may be negative
        for (int right = k; right < nums.length; right++) {
            window += nums[right] - nums[right - k]; // nums[right] enters, nums[right - k] leaves
            best = Math.max(best, window);
        }
        return (double) best / k; // divide as a double: best / k alone would truncate
    }
}
