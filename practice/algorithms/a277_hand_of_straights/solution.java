import java.util.*;

class Solution {
    public boolean isNStraightHand(int[] hand, int groupSize) {
        if (hand.length % groupSize != 0) return false;
        Map<Integer, Integer> count = new HashMap<>();
        for (int card : hand) count.merge(card, 1, Integer::sum);
        int[] sorted = hand.clone();
        Arrays.sort(sorted);
        // Smallest number first: every copy of x still left must be the lowest card of its
        // group, so `starts` groups x, x + 1, ..., x + groupSize - 1 are forced.
        for (int x : sorted) {
            int starts = count.get(x);
            if (starts == 0) continue; // used up, by lower groups or by an earlier copy of x
            for (int card = x; card < x + groupSize; card++) {
                int have = count.getOrDefault(card, 0);
                if (have < starts) return false;
                count.put(card, have - starts);
            }
        }
        return true;
    }
}
