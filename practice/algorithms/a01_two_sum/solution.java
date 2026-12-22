import java.util.*;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        // Every element to the left of i: value -> index. Looking a value up is O(1) on average,
        // which replaces the brute force's inner loop.
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            // The only value that completes a pair with nums[i]. Both numbers are within 10^9 of
            // zero, so the difference is within 2 * 10^9 and still fits in an int.
            int need = target - nums[i];
            // One get instead of containsKey and then get: null means "not seen". It has to be an
            // Integer, because unboxing null into an int throws a NullPointerException.
            Integer j = seen.get(need);
            if (j != null) {
                // seen holds only earlier elements, so this is never nums[i] paired with itself.
                return new int[] {j, i};
            }
            seen.put(nums[i], i); // record it after the lookup, for the elements still to come
        }
        return new int[0]; // not reached: every input has exactly one answer
    }
}
