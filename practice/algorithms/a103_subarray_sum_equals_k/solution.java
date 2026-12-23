import java.util.*;

class Solution {
    public int subarraySum(int[] nums, int k) {
        // A subarray ending at i sums to k exactly when an earlier running total equals
        // total - k, so count the earlier totals by value as we go.
        // int is wide enough: |total| <= 2 * 10^7, and the answer fits by the constraints.
        Map<Integer, Integer> seen = new HashMap<>();
        seen.put(0, 1); // the empty prefix sums to 0, so subarrays starting at index 0 count
        int total = 0, count = 0;
        for (int x : nums) {
            total += x;
            count += seen.getOrDefault(total - k, 0); // look up before recording (k may be 0)
            seen.merge(total, 1, Integer::sum);
        }
        return count;
    }
}
