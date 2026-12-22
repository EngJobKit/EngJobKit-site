import java.util.*;

class Solution {
    public int search(int[] nums, int target) {
        // The rotated array is two sorted runs: first the values >= nums[0], then the values
        // < nums[0] (an empty run when the array isn't rotated). Comparing a value with nums[0]
        // says which run it belongs to. The first run is a prefix of the array, the second a
        // suffix.
        int first = nums[0];
        boolean targetInFirst = target >= first;

        // Binary search over the closed range [lo, hi]. The promise kept on every step: if
        // target is in nums, its index is inside [lo, hi].
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2; // rounds down; lo + hi could overflow in a huge array
            if (nums[mid] == target) return mid;
            boolean midInFirst = nums[mid] >= first;
            if (midInFirst != targetInFirst) {
                // Different runs: the target's whole run is on one side of mid.
                if (targetInFirst) {
                    hi = mid - 1; // mid is in the second run, and the first run is to its left
                } else {
                    lo = mid + 1; // mid is in the first run, and the second run is to its right
                }
            } else if (nums[mid] < target) {
                // Same run, and a run is sorted: an ordinary binary search step.
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return -1; // the range is empty: target isn't in nums
    }
}
