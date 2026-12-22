import java.util.*;

class Solution {
    public boolean containsDuplicate(int[] nums) {
        // Every value met so far. "Have I seen x?" is an O(1) lookup in a hash set (on average),
        // which replaces the brute force's scan of the rest of the array.
        Set<Integer> seen = new HashSet<>();
        for (int x : nums) {
            // add does the lookup and the insert in one call: false means x was already there.
            if (!seen.add(x)) return true; // the second copy of x: stop at the first repeat
        }
        // Every add succeeded, so each value was new when we met it: all are distinct.
        return false;
    }
}
