import java.util.*;

class Solution {
    public boolean uniqueOccurrences(int[] arr) {
        // Step 1: one pass gives every value's count. merge adds 1, or puts 1 for a new key.
        Map<Integer, Integer> counts = new HashMap<>();
        for (int x : arr) counts.merge(x, 1, Integer::sum);

        // Step 2: Contains Duplicate on the counts, one per distinct value. add returns false
        // when the count is already in the set: an earlier value occurs exactly as often.
        Set<Integer> seenCounts = new HashSet<>();
        for (int c : counts.values()) {
            if (!seenCounts.add(c)) return false;
        }
        return true;
    }
}
