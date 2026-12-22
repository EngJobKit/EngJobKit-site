import java.util.*;

class Solution {
    // One heap entry: the value at the front of a stream, and which stream it is.
    private record Head(int value, int stream) {}

    public int[] kCommon(int[][] streams, int k) {
        // Read each stream only from the front, one value at a time, as if it were a live feed.
        List<PrimitiveIterator.OfInt> feeds = new ArrayList<>();
        for (int[] stream : streams) feeds.add(Arrays.stream(stream).iterator());

        // One entry per stream that still has values, smallest value first. The heap never holds
        // more than x entries, however long the streams are.
        PriorityQueue<Head> heap = new PriorityQueue<>(Comparator.comparingInt(Head::value));
        for (int i = 0; i < feeds.size(); i++) {
            if (feeds.get(i).hasNext()) heap.add(new Head(feeds.get(i).nextInt(), i));
        }

        List<Integer> found = new ArrayList<>();
        // With fewer than k streams left, every unread value is in fewer than k streams.
        while (heap.size() >= k) {
            // The smallest head is the smallest value not handled yet. Every stream containing
            // it has it at the front right now (their smaller values are all handled).
            int value = heap.peek().value();
            int count = 0;
            while (!heap.isEmpty() && heap.peek().value() == value) {
                int i = heap.poll().stream();
                count++; // each stream has one entry, so this counts streams, not copies
                PrimitiveIterator.OfInt feed = feeds.get(i);
                while (feed.hasNext()) {
                    int next = feed.nextInt();
                    if (next != value) { // skip this stream's other copies of value
                        heap.add(new Head(next, i)); // the stream's next, larger value
                        break;
                    }
                }
            }
            if (count >= k) found.add(value);
        }
        return found.stream().mapToInt(Integer::intValue).toArray();
    }
}
