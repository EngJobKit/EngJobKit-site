import java.util.*;

class Solution {
    public void sortColors(int[] nums) {
        // Regions: [0, low) all 0s, [low, mid) all 1s, [mid, high] unexamined, (high, n) all 2s.
        int low = 0, mid = 0, high = nums.length - 1;
        while (mid <= high) {
            if (nums[mid] == 0) {
                // Onto the end of the 0s. A 1 (or the same cell) comes back: mid moves on too.
                swap(nums, low++, mid++);
            } else if (nums[mid] == 1) {
                mid++; // extends the 1s region as it is
            } else {
                // Onto the front of the 2s. What comes back is unexamined, so mid stays.
                swap(nums, mid, high--);
            }
        }
    }

    private static void swap(int[] nums, int i, int j) {
        int tmp = nums[i];
        nums[i] = nums[j];
        nums[j] = tmp;
    }
}
