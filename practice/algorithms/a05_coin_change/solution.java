import java.util.*;

class Solution {
    public int coinChange(int[] coins, int amount) {
        // fewest[a] = the fewest coins that add up to exactly a, or `impossible` if no combination
        // does. No answer needs more than `amount` coins (the smallest coin is 1), so amount + 1
        // is larger than any real count, and an impossible amount needs no special case until the
        // very end. Integer.MAX_VALUE would be a trap here: adding 1 to it wraps to a negative
        // number, which then looks like the best answer of all.
        int impossible = amount + 1;
        int[] fewest = new int[amount + 1];
        Arrays.fill(fewest, impossible);
        fewest[0] = 0; // paying nothing takes no coins

        // Bottom-up: every amount is built from smaller amounts, which are already final.
        for (int a = 1; a <= amount; a++) {
            for (int c : coins) {
                // Try c as the last coin: the coins before it pay a - c. The c <= a check comes
                // first, because a negative index throws.
                if (c <= a && fewest[a - c] + 1 < fewest[a]) {
                    fewest[a] = fewest[a - c] + 1;
                }
            }
        }

        // Convert "impossible" to the -1 the problem asks for only here, at the end.
        return fewest[amount] == impossible ? -1 : fewest[amount];
    }
}
