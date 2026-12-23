import java.util.*;

class Solution {
    public boolean canPartition(int[] nums) {
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 != 0) return false; // an odd total can't be split into two equal sums
        // Two equal groups exist exactly when some subset adds up to half the total.
        int target = total / 2;

        // reachable[s] = some subset of the numbers seen so far adds up to exactly s.
        boolean[] reachable = new boolean[target + 1];
        reachable[0] = true; // the empty subset
        for (int x : nums) {
            // Downwards, so reachable[s - x] still means "without x": each number used once.
            for (int s = target; s >= x; s--) {
                if (reachable[s - x]) reachable[s] = true;
            }
            if (reachable[target]) return true;
        }
        return false;
    }
}
