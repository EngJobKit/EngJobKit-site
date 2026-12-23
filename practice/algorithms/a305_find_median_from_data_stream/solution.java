import java.util.*;

class MedianFinder {
    // The smaller half of the numbers as a max-heap, and the larger half as a min-heap. Between
    // calls: every number in low <= every number in high, and low holds as many numbers as
    // high or one more. The median is then low's top, or the average of the two tops.
    private final PriorityQueue<Integer> low = new PriorityQueue<>(Collections.reverseOrder());
    private final PriorityQueue<Integer> high = new PriorityQueue<>();

    public MedianFinder() {
    }

    public void addNum(int num) {
        // Through low and on to high: the number that reaches high is low's largest, so the
        // order holds whichever half num belongs in.
        low.offer(num);
        high.offer(low.poll());
        // low may hold one extra number, never high.
        if (high.size() > low.size()) low.offer(high.poll());
    }

    public double findMedian() {
        if (low.size() > high.size()) return low.peek();
        return (low.peek() + high.peek()) / 2.0;  // 2.0, not 2: integer division would round
    }
}
