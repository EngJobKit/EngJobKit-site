import java.util.*;

class Solution {
    public int findMaxLength(int[] nums) {
        // Count each 1 as +1 and each 0 as -1. A subarray is balanced exactly when the running
        // balance is the same just before it starts and at its last element. Remember the first
        // index where each balance appears; a later index with the same balance closes the
        // longest balanced subarray ending there.
        // The balance stays within -n..n, so an array indexed by balance + n replaces a hash map.
        int n = nums.length;
        int[] firstSeen = new int[2 * n + 1];
        Arrays.fill(firstSeen, Integer.MIN_VALUE); // not seen yet
        firstSeen[n] = -1; // balance 0 before any element, "at index -1"

        int balance = 0, best = 0;
        for (int i = 0; i < n; i++) {
            balance += nums[i] == 1 ? 1 : -1;
            int slot = balance + n;
            if (firstSeen[slot] == Integer.MIN_VALUE) {
                firstSeen[slot] = i; // keep only the first index: it gives the longest subarray
            } else {
                best = Math.max(best, i - firstSeen[slot]);
            }
        }
        return best;
    }
}
