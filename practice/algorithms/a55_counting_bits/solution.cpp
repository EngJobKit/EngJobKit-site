#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> countBits(int n) {
        vector<int> counts(n + 1, 0);  // counts[0] = 0 is the base case: 0 has no 1s
        for (int i = 1; i <= n; i++) {
            // i >> 1 is i without its last bit. It is smaller than i, so its count is already
            // known. The dropped bit, i & 1, adds one more if it is a 1.
            counts[i] = counts[i >> 1] + (i & 1);  // the brackets matter: + binds tighter than &
        }
        return counts;
    }
};
