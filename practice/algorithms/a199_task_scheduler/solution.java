import java.util.*;

class Solution {
    public int leastInterval(String[] tasks, int n) {
        // Only how many tasks each label has matters, so count them (26 labels at most).
        int[] counts = new int[26];
        for (String task : tasks) counts[task.charAt(0) - 'A']++;

        // The remaining counts of the labels ready to run; the reversed order makes it a max-heap.
        // Labels with equal counts are interchangeable, so the counts are all the heap needs.
        PriorityQueue<Integer> ready = new PriorityQueue<>(Collections.reverseOrder());
        for (int count : counts) if (count > 0) ready.add(count);

        // Labels cooling down, as {time they can run again, count left}. Every cooldown has the
        // same length, so they become ready in the order they were added: a FIFO queue.
        ArrayDeque<int[]> cooling = new ArrayDeque<>();

        int time = 0;
        while (!ready.isEmpty() || !cooling.isEmpty()) {
            // Labels whose cooldown has ended compete with the ready ones again.
            while (!cooling.isEmpty() && cooling.peek()[0] <= time) ready.add(cooling.poll()[1]);

            if (!ready.isEmpty()) {
                // Greedy: run the ready label with the most tasks left.
                int left = ready.poll() - 1;
                if (left > 0) cooling.add(new int[] {time + n + 1, left}); // runs again at time + n + 1
                time++;
            } else {
                // Nothing can run: idle until the first cooling label is ready, in one jump.
                time = cooling.peek()[0];
            }
        }
        return time;
    }
}
