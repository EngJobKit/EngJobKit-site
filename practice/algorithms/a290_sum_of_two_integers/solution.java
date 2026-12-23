import java.util.*;

class Solution {
    public int getSum(int a, int b) {
        // A Java int has exactly 32 bits and wraps around, so a carry out of bit 31 simply
        // disappears and negative numbers (two's complement) need no special case.
        while (b != 0) {
            // XOR adds each column on its own and drops the carries. AND marks the columns where
            // both bits are 1, and each of those sends a carry one column to the left.
            int carry = (a & b) << 1;
            a ^= b; // the sum without the carries
            b = carry; // the carries still to add: the next round adds them the same way
        }
        return a;
    }
}
