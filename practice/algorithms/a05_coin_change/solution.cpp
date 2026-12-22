#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        // fewest[a] = the fewest coins that add up to exactly a, or `impossible` if no combination
        // does. No answer needs more than `amount` coins (the smallest coin is 1), so amount + 1
        // is larger than any real count, and an impossible amount needs no special case until the
        // very end. INT_MAX would be a trap here: INT_MAX + 1 is signed overflow, which is
        // undefined behaviour.
        const int impossible = amount + 1;
        vector<int> fewest(amount + 1, impossible);
        fewest[0] = 0;  // paying nothing takes no coins

        // Bottom-up: every amount is built from smaller amounts, which are already final.
        for (int a = 1; a <= amount; a++) {
            for (int c : coins) {
                // Try c as the last coin: the coins before it pay a - c. The c <= a check matters:
                // [] doesn't check its index, so a negative one would read memory outside the
                // vector instead of failing.
                if (c <= a && fewest[a - c] + 1 < fewest[a]) {
                    fewest[a] = fewest[a - c] + 1;
                }
            }
        }

        // Convert "impossible" to the -1 the problem asks for only here, at the end.
        return fewest[amount] == impossible ? -1 : fewest[amount];
    }
};
