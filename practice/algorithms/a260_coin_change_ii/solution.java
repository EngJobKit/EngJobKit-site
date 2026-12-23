import java.util.*;

class Solution {
    public int change(int amount, int[] coins) {
        // ways[a] = the number of combinations, using only the coins seen so far, that add up to
        // exactly a. With no coins yet, only 0 can be made, in one way: the empty combination.
        //
        // The answer fits in an int, but ways[a] for another amount may not: with even coins and
        // an odd amount the answer is 0 while the even entries grow huge. That is safe here. int
        // additions wrap around modulo 2^32, so every entry stays right modulo 2^32, and the
        // answer, which does fit, comes out exact.
        int[] ways = new int[amount + 1];
        ways[0] = 1;

        // Coins in the outer loop: each combination is built in one fixed order (all of its first
        // coin, then all of its second...), so 1 + 2 and 2 + 1 are counted once.
        for (int c : coins) {
            // Amounts upwards: ways[a - c] already includes c, so c can be used again.
            for (int a = c; a <= amount; a++) {
                ways[a] += ways[a - c];
            }
        }
        return ways[amount];
    }
}
