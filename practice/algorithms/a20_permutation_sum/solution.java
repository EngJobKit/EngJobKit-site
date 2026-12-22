import java.util.*;

class Solution {
    public int combinationSum4(int[] nums, int target) {
        // ways[t] = the number of ordered sequences of nums that add up to t.
        // A sequence for t starts with some x <= t, followed by any sequence for t - x, and
        // different first numbers give different sequences, so:
        //     ways[t] = the sum of ways[t - x] over the x in nums with x <= t
        int[] sorted = nums.clone(); // Arrays.sort works in place: leave the caller's array alone
        Arrays.sort(sorted); // lets the inner loop stop at the first number that overshoots

        // The answer fits in an int, but ways[t] for a smaller t may not: with even numbers and an
        // odd target the answer is 0 while the even entries grow huge. That is safe here. int
        // additions wrap around modulo 2^32, so every entry stays right modulo 2^32, and the
        // answer, which does fit, comes out exact.
        int[] ways = new int[target + 1];
        ways[0] = 1; // the empty sequence is the one way to finish when nothing is left
        // The target loop is on the outside, so every first number is tried for every t and
        // 1 + 2 and 2 + 1 are both counted. (Numbers on the outside would count combinations.)
        for (int t = 1; t <= target; t++) {
            int total = 0;
            for (int x : sorted) {
                if (x > t) break; // x, and every larger number, overshoots t
                total += ways[t - x]; // the sequences that start with x
            }
            ways[t] = total;
        }
        return ways[target];
    }
}
