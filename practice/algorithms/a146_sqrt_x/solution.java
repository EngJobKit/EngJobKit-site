import java.util.*;

class Solution {
    public int mySqrt(int x) {
        // Binary search for the last r with r * r <= x. The answer is always in [lo, hi].
        // Work in longs: hi can be Integer.MAX_VALUE, so lo + hi + 1 overflows an int, and so
        // does mid * mid once mid passes 46,340 (often to a negative number, which looks like a
        // yes).
        long lo = 0, hi = x;
        while (lo < hi) {
            long mid = (lo + hi + 1) / 2; // round up, since a yes sets lo = mid
            if (mid * mid <= x) {
                lo = mid; // fits: the answer is mid or larger
            } else {
                hi = mid - 1; // too big: the answer is below mid
            }
        }
        return (int) lo; // at most 46,340, so it fits back in an int
    }
}
