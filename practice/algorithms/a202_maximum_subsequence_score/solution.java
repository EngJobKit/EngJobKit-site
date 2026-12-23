import java.util.*;

class Solution {
    public long maxScore(int[] nums1, int[] nums2, int k) {
        // Walk the indices from the largest nums2 to the smallest. At each step the current nums2
        // value is the smallest seen so far, so it can serve as the minimum of any set chosen from
        // the indices seen so far, and the best such set takes their k largest nums1 values.
        int n = nums1.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(nums2[b], nums2[a])); // nums2 descending

        // A min-heap of the k largest nums1 values seen so far, and their sum. The sum reaches
        // 10^10 and the score 10^15, so both are long.
        PriorityQueue<Integer> chosen = new PriorityQueue<>();
        long total = 0, best = 0;

        for (int i : order) {
            chosen.add(nums1[i]);
            total += nums1[i];
            if (chosen.size() > k) total -= chosen.poll(); // keep only the k largest
            if (chosen.size() == k) {
                // Every chosen index has nums2 >= nums2[i]: this is at most their real score.
                best = Math.max(best, total * nums2[i]);
            }
        }
        return best;
    }
}
