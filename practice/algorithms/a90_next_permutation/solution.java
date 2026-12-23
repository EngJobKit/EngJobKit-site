import java.util.*;

class Solution {
    public void nextPermutation(int[] nums) {
        int n = nums.length;
        // Step 1: the pivot is the rightmost i with nums[i] < nums[i + 1]. The suffix after it
        // never increases, so it is already as large as it can be.
        int i = n - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) i--;
        if (i >= 0) {
            // Step 2: swap the pivot with the rightmost suffix value larger than it, the smallest
            // possible increase. Taking the rightmost keeps the suffix non-increasing.
            int j = n - 1;
            while (nums[j] <= nums[i]) j--;
            swap(nums, i, j);
        }
        // Step 3: reverse the suffix into increasing order. With no pivot (i == -1) the whole
        // array is reversed: the largest permutation wraps round to the smallest.
        for (int lo = i + 1, hi = n - 1; lo < hi; lo++, hi--) swap(nums, lo, hi);
    }

    private static void swap(int[] nums, int a, int b) {
        int tmp = nums[a];
        nums[a] = nums[b];
        nums[b] = tmp;
    }
}
