#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int trailingZeroes(int n) {
        // Every trailing zero is a factor 10 = 2 * 5 of n!. Among 1..n there are always more
        // factors of 2 than of 5, so the number of 10s is the number of 5s:
        // n / 5 + n / 25 + n / 125 + ... (multiples of 25 hold a second 5, of 125 a third).
        int zeros = 0;
        while (n > 0) {
            // (n / 5) / 5 == n / 25, so dividing n again and again gives each term in turn.
            // Multiplying a power of 5 instead (p *= 5) would overflow an int for n near 2^31.
            n /= 5;
            zeros += n;
        }
        return zeros;
    }
};
