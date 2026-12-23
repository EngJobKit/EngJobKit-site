import java.util.*;

class Solution {
    public int maxOperations(int[] nums, int k) {
        // x can only pair with k - x, and any copy of k - x is as good as any other, so pairing
        // greedily, as soon as a partner is available, never loses an operation.
        Map<Integer, Integer> waiting = new HashMap<>(); // value -> unpaired copies seen so far
        int ops = 0;
        for (int x : nums) {
            int need = k - x; // k and x are positive and at most 10^9: no overflow
            int copies = waiting.getOrDefault(need, 0);
            if (copies > 0) {
                waiting.put(need, copies - 1); // use up one waiting copy of the partner
                ops++;
            } else {
                // No partner yet: x waits. It is added only after the lookup, so it can never pair
                // with itself (a value equal to k / 2 needs a second copy).
                waiting.merge(x, 1, Integer::sum);
            }
        }
        return ops;
    }
}
