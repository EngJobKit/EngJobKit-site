import java.util.*;

class Solution {
    public int findMaximizedCapital(int k, int w, int[] profits, int[] capital) {
        // Sorted by capital requirement, the affordable projects are always a prefix, and the
        // prefix only grows because capital never goes down. Sort indices by requirement so each
        // profit stays with its own requirement.
        int n = profits.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingInt(i -> capital[i]));
        int unlocked = 0; // order[0..unlocked-1] have been pushed onto the heap

        // Profits of the projects we can afford and haven't done; reversed order = max-heap.
        PriorityQueue<Integer> affordable = new PriorityQueue<>(Collections.reverseOrder());

        for (int step = 0; step < k; step++) {
            // Every project finished so far may have unlocked more: push their profits.
            while (unlocked < n && capital[order[unlocked]] <= w) {
                affordable.add(profits[order[unlocked]]);
                unlocked++;
            }
            // Nothing affordable now means nothing ever: capital only grows by doing projects.
            if (affordable.isEmpty()) break;

            // Greedy: the most profitable affordable project. The problem promises the answer
            // fits in an int.
            w += affordable.poll();
        }
        return w;
    }
}
