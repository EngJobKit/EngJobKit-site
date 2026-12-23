#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int numTilings(int n) {
        const long long MOD = 1'000'000'007;
        // Building left to right, the uncovered part starts with a straight edge or with one
        // cell sticking out, so two counts describe every state:
        //   full[k] = ways to cover exactly the first k columns
        //   part[k] = ways to cover the first k columns plus the top cell of column k
        // (the bottom version is the mirror image, with the same count).
        // long long, because 2 * part + full + full can reach 4 * MOD, past the int range.
        vector<long long> full(n + 1, 0), part(n + 1, 0);
        full[0] = 1;  // the empty board
        full[1] = 1;  // one upright domino
        part[1] = 1;  // a tromino covering column 0 and the top of column 1
        for (int k = 2; k <= n; k++) {
            // last tile: upright domino, two flat dominoes, or a tromino in a top or bottom notch
            full[k] = (full[k - 1] + full[k - 2] + 2 * part[k - 2]) % MOD;
            // the sticking-out cell: a tromino with column k - 1, or a flat domino on top
            part[k] = (full[k - 1] + part[k - 1]) % MOD;
        }
        return (int)full[n];
    }
};
