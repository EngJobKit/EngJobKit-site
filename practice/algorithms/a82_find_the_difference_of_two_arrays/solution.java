import java.util.*;

class Solution {
    public List<List<Integer>> findDifference(int[] nums1, int[] nums2) {
        // A set answers "is x in this array?" in O(1) on average, and keeps each value once.
        Set<Integer> set1 = new HashSet<>(), set2 = new HashSet<>();
        for (int x : nums1) set1.add(x);
        for (int x : nums2) set2.add(x);
        return List.of(missingFrom(set1, set2), missingFrom(set2, set1));
    }

    // The values of from that other lacks, in any order (a HashSet has none).
    private List<Integer> missingFrom(Set<Integer> from, Set<Integer> other) {
        List<Integer> result = new ArrayList<>();
        for (int x : from) {
            if (!other.contains(x)) result.add(x);
        }
        return result;
    }
}
