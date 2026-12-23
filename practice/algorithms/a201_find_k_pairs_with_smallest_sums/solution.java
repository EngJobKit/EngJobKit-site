import java.util.*;

class Solution {
    public List<List<Integer>> kSmallestPairs(int[] nums1, int[] nums2, int k) {
        // Think of a grid: row i, column j holds nums1[i] + nums2[j]. Every row is sorted, so the k
        // smallest cells come from merging the rows. Heap entries are {sum, i, j}: the next unused
        // cell of each row in play. A sum is at most 2 * 10^9 in absolute value, which fits in an
        // int, but comparing with a[0] - b[0] could overflow, so use Integer.compare.
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        // Only the first min(k, nums1.length) rows can matter.
        for (int i = 0; i < Math.min(k, nums1.length); i++) {
            heap.add(new int[] {nums1[i] + nums2[0], i, 0});
        }

        List<List<Integer>> pairs = new ArrayList<>();
        while (!heap.isEmpty()) {
            int[] cell = heap.poll(); // the smallest cell not taken yet
            int i = cell[1], j = cell[2];
            pairs.add(List.of(nums1[i], nums2[j])); // the answer holds values, not positions
            if (pairs.size() == k) break;
            // The next cell of the same row becomes that row's candidate.
            if (j + 1 < nums2.length) heap.add(new int[] {nums1[i] + nums2[j + 1], i, j + 1});
        }
        return pairs;
    }
}
