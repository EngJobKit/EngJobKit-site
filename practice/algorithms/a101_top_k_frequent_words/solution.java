import java.util.*;

class Solution {
    // A word and its count, ordered the way the answer lists words: higher count first, and for
    // equal counts alphabetical order. The smallest Entry is the answer's first word.
    private record Entry(String word, int count) implements Comparable<Entry> {
        public int compareTo(Entry other) {
            if (count != other.count) return Integer.compare(other.count, count); // larger first
            return word.compareTo(other.word); // then alphabetical
        }
    }

    public List<String> topKFrequent(String[] words, int k) {
        // Step 1: count each word in one pass.
        Map<String, Integer> counts = new HashMap<>();
        for (String w : words) counts.merge(w, 1, Integer::sum);

        // Step 2: one Entry per distinct word. Given a whole collection, PriorityQueue
        // heapifies it at once (O(m) in the standard library) instead of adding one at a time.
        List<Entry> entries = new ArrayList<>(counts.size());
        counts.forEach((word, count) -> entries.add(new Entry(word, count)));
        PriorityQueue<Entry> heap = new PriorityQueue<>(entries);

        // Step 3: the root is always the next word of the answer; k polls give the first k.
        List<String> top = new ArrayList<>(k);
        for (int i = 0; i < k; i++) top.add(heap.poll().word());
        return top;
    }
}
