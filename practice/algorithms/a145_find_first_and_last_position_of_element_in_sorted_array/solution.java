import java.util.*;

class Solution {
    public int[] searchRange(int[] nums, int target) {
        // The run of target starts at the first value >= target and ends just before the first
        // value > target. Two boundary searches, O(log n) whatever the run's length.
        int first = firstWhere(nums, target, false);
        if (first == nums.length || nums[first] != target) return new int[] {-1, -1};
        int last = firstWhere(nums, target, true) - 1;
        return new int[] {first, last};
    }

    // The first index whose value is >= x (or > x when strict), or nums.length if there is none.
    // The strict flag replaces searching for x + 1, which would overflow at Integer.MAX_VALUE.
    private int firstWhere(int[] nums, int x, boolean strict) {
        int lo = 0, hi = nums.length; // half-open: nums.length means "none"
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            boolean yes = strict ? nums[mid] > x : nums[mid] >= x;
            if (yes) {
                hi = mid; // the first yes is mid or left of it: keep looking left
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
