#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    // n arrives as a long long holding an unsigned 32-bit value (0 to 2^32 - 1), and the result
    // is returned the same way: values from 2^31 up don't fit in an int.
    long long reverseBits(long long n) {
        long long result = 0;
        // Exactly 32 steps: n's leading zeros must become the result's trailing zeros.
        for (int i = 0; i < 32; i++) {
            // Pop n's lowest bit and push it onto the right end of result. Bit 0, pushed first,
            // ends up in bit 31.
            result = (result << 1) | (n & 1);
            n >>= 1;
        }
        return result;
    }
};
