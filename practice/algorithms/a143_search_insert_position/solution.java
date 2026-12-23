import java.util.*;

class Solution {
    public int searchInsert(int[] nums, int target) {
        // The first index with nums[i] >= target, or nums.length if there is none. Half-open
        // range: hi starts one past the end, since nums.length is a possible answer.
        int lo = 0, hi = nums.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2; // rounds down, so mid < hi and nums[mid] exists
            if (nums[mid] >= target) {
                hi = mid; // a yes: the answer is mid or left of it
            } else {
                lo = mid + 1; // a no: the answer is right of mid
            }
        }
        return lo;
    }
}
