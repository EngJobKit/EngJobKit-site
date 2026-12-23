import java.util.*;

class Solution {
    public int[][] kClosest(int[][] points, int k) {
        // A max-heap of the k closest points seen so far, keyed on squared distance: the root is
        // the FARTHEST kept point, the one a closer newcomer pushes out. Each entry is
        // {x*x + y*y, x, y}; the squared distance is at most 2 * 10^8, so it fits in an int.
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));

        for (int[] p : points) {
            int d = p[0] * p[0] + p[1] * p[1];
            if (heap.size() < k) {
                heap.add(new int[] {d, p[0], p[1]}); // still filling up to k points
            } else if (d < heap.peek()[0]) {
                // Closer than the farthest kept point: it takes that point's place.
                heap.poll();
                heap.add(new int[] {d, p[0], p[1]});
            }
            // Otherwise k kept points are at least as close: this one can't be in the answer.
        }

        // The heap holds exactly the k closest points; the order doesn't matter.
        int[][] result = new int[heap.size()][];
        int i = 0;
        for (int[] entry : heap) result[i++] = new int[] {entry[1], entry[2]};
        return result;
    }
}
