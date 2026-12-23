#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int getSum(int a, int b) {
        // Work on unsigned 32-bit copies: unsigned arithmetic wraps around by definition, so a
        // carry out of bit 31 just disappears. (Shifting a negative int left was undefined
        // behaviour before C++20.) The bit patterns are the same as the ints'.
        uint32_t x = a, y = b;
        while (y != 0) {
            // XOR adds each column on its own and drops the carries. AND marks the columns where
            // both bits are 1, and each of those sends a carry one column to the left.
            uint32_t carry = (x & y) << 1;
            x ^= y;     // the sum without the carries
            y = carry;  // the carries still to add: the next round adds them the same way
        }
        return static_cast<int>(x);  // the same 32 bits read as signed (well defined in C++20)
    }
};
