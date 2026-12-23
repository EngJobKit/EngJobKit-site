import java.util.*;

class KthLargest {
    // A min-heap of the k largest values seen so far: its smallest, peek(), is the k-th largest.
    private final int k;
    private final PriorityQueue<Integer> heap = new PriorityQueue<>();

    public KthLargest(int k, int[] nums) {
        this.k = k;
        for (int x : nums) add(x);
    }

    public int add(int val) {
        if (heap.size() < k) {
            heap.offer(val);
        } else if (val > heap.peek()) {
            // val joins the k largest, and the smallest of them drops out.
            heap.poll();
            heap.offer(val);
        }
        // Otherwise val is too small to be among the k largest, and nothing changes.
        return heap.peek();
    }
}
