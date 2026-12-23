import java.util.*;

class Solution {
    public int lastStoneWeight(int[] stones) {
        // PriorityQueue is a min-heap by default; the reversed order puts the heaviest on top.
        PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder());
        for (int weight : stones) heap.add(weight);

        // One iteration is one turn: smash the two heaviest stones.
        while (heap.size() > 1) {
            int y = heap.poll(); // the heaviest stone
            int x = heap.poll(); // the next heaviest, so x <= y
            // The lighter stone is destroyed and the heavier one goes back, y - x lighter.
            // When y == x both are destroyed: push nothing.
            if (y > x) heap.add(y - x);
        }

        // The last pair may have destroyed each other, leaving no stone at all.
        return heap.isEmpty() ? 0 : heap.peek();
    }
}
