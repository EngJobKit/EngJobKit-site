import java.util.*;

class Solution {
    public int[] successfulPairs(int[] spells, int[] potions, long success) {
        // Sort the potions once; for each spell the potions that work are a suffix.
        int[] sorted = potions.clone(); // leave the caller's array alone
        Arrays.sort(sorted);
        int m = sorted.length;
        int[] result = new int[spells.length];
        for (int i = 0; i < spells.length; i++) {
            result[i] = m - firstStrongEnough(sorted, spells[i], success);
        }
        return result;
    }

    // The first index whose potion makes a successful pair with this spell, or m if none does.
    // Products reach 10^10, so multiply in 64 bits: an int would wrap around to a negative value.
    private int firstStrongEnough(int[] sorted, int spell, long success) {
        int lo = 0, hi = sorted.length; // half-open: sorted.length means "none"
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if ((long) spell * sorted[mid] >= success) {
                hi = mid; // works: the first that works is mid or left of it
            } else {
                lo = mid + 1; // too weak, and so is everything left of it
            }
        }
        return lo;
    }
}
