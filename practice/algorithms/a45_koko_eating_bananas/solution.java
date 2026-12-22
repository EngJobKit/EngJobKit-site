import java.util.*;

class Solution {
    public int minEatingSpeed(int[] piles, int h) {
        // Binary search over the answer (the speed), not over the piles. Every speed below the
        // answer is too slow and every speed from the answer up fits, so we look for the boundary.
        // The answer is always inside [lo, hi]: no speed is below 1, and at speed max(piles)
        // each pile takes one hour, which fits because there are at most h piles.
        int lo = 1, hi = 1;
        for (int p : piles) hi = Math.max(hi, p);
        while (lo < hi) {
            // Rounds down, so mid < hi and the range always shrinks. lo + (hi - lo) / 2 is the
            // form of (lo + hi) / 2 that can't overflow.
            int mid = lo + (hi - lo) / 2;
            if (hoursNeeded(piles, mid) <= h) {
                hi = mid; // mid is fast enough: the answer is mid or slower (keep mid)
            } else {
                lo = mid + 1; // mid is too slow: the answer is faster
            }
        }
        return lo; // lo == hi: the slowest speed that fits
    }

    // A long: at a low speed, 10^4 piles of 10^9 bananas take far more hours than an int holds,
    // and an overflowed total could look small enough to fit.
    private long hoursNeeded(int[] piles, int k) {
        long hours = 0;
        for (int p : piles) {
            // A pile of p bananas takes ceil(p / k) hours: a part-eaten last hour still counts.
            // Integer division rounds down, and (p + k - 1) / k is the ceiling with no floating
            // point. The sum p + k - 1 is below 2 * 10^9, so it just fits in an int.
            hours += (p + k - 1) / k;
        }
        return hours;
    }
}
