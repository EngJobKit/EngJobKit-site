import java.util.*;

class Solution {
    public int lengthOfLIS(int[] nums) {
        // tails[k] = the smallest value that can end a strictly increasing subsequence of
        // length k + 1, among the numbers seen so far. A smaller tail is never worse: anything
        // that could follow a bigger tail could also follow it. tails is strictly increasing,
        // so each number's place in it can be found by binary search.
        //
        // (The O(n^2) dynamic programming answer is: ending[i] = 1 + max(ending[j]) over the
        // j < i with nums[j] < nums[i]; the result is max(ending). This is the O(n log n)
        // follow-up.)
        int[] tails = new int[nums.length]; // only the first `length` slots are in use
        int length = 0;
        for (int x : nums) {
            // The first tail >= x. binarySearch returns the index of x if it is there (only one
            // tail can equal x, since they are strictly increasing), and otherwise
            // -(insertion point) - 1, which is undone here.
            int k = Arrays.binarySearch(tails, 0, length, x);
            if (k < 0) k = -k - 1;
            // Two cases, one assignment. k == length: x is bigger than every tail, so the longest
            // run grows by one. Otherwise a run of length k + 1 can now end in x, a smaller tail
            // (or an equal one: an equal value replaces its twin instead of extending the run,
            // which keeps the run *strictly* increasing).
            tails[k] = x;
            if (k == length) length++;
        }
        // tails may not be a real subsequence (for [3, 4, 1] it ends as [1, 4]), but its
        // length is the length of the longest one.
        return length;
    }
}
