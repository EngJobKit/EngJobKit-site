import java.util.*;

class Solution {
    // n arrives as a long holding an unsigned 32-bit value (0 to 2^32 - 1), since values from
    // 2^31 up don't fit in an int.
    public int hammingWeight(long n) {
        // n - 1 flips the lowest 1 bit to 0 and the 0s below it to 1, so n & (n - 1) clears the
        // lowest 1 bit. The loop runs once per 1 bit. (Long.bitCount(n) is the built-in.)
        int count = 0;
        while (n != 0) {
            n &= n - 1;
            count++;
        }
        return count;
    }
}
