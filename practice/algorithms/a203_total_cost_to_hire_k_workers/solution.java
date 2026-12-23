import java.util.*;

class Solution {
    public long totalCost(int[] costs, int k, int candidates) {
        // Two min-heaps hold the costs of the workers the rules look at: the front window and the
        // back window. left and right are the next unseen workers from each end.
        PriorityQueue<Integer> front = new PriorityQueue<>(), back = new PriorityQueue<>();
        int left = 0, right = costs.length - 1;
        long total = 0; // up to 10^5 hires of up to 10^9 each: needs 64 bits

        for (int round = 0; round < k; round++) {
            // Top up both windows, only while the pointers haven't crossed, so no worker is ever
            // in both heaps.
            while (front.size() < candidates && left <= right) front.add(costs[left++]);
            while (back.size() < candidates && left <= right) back.add(costs[right--]);

            // Hire the cheaper root; a tie goes to the front (smaller index). One heap can be
            // empty near the end.
            if (!back.isEmpty() && (front.isEmpty() || back.peek() < front.peek())) {
                total += back.poll();
            } else {
                total += front.poll();
            }
        }
        return total;
    }
}
