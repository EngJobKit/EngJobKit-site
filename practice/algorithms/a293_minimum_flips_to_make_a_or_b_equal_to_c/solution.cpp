#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minFlips(int a, int b, int c) {
        // OR works column by column, and a flip touches one column, so each bit position can be
        // fixed on its own: the answer is the sum of the cheapest fix for every column.
        int flips = 0;
        // Run until all three are 0, not just c: a 1 in a or b above c's highest bit must still
        // be cleared. (All three are non-negative, so >> shifts in zeros.)
        while ((a | b | c) != 0) {
            int bitA = a & 1, bitB = b & 1, bitC = c & 1;  // the lowest column
            if (bitC == 1) {
                // c wants a 1 here: one 1 among a and b is enough. If both are 0, set one.
                if ((bitA | bitB) == 0) flips++;
            } else {
                // c wants a 0 here: every 1 in a or b must be cleared, which can take two flips.
                flips += bitA + bitB;
            }
            // Move on to the next column.
            a >>= 1;
            b >>= 1;
            c >>= 1;
        }
        return flips;
    }
};
