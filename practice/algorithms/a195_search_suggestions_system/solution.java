import java.util.*;

class Solution {
    public List<List<String>> suggestedProducts(String[] products, String searchWord) {
        // In sorted order, the products that start with a prefix form one block, and the block
        // begins where the prefix itself would be inserted. So the suggestions for a prefix are
        // the (up to) three products from that point that really do start with it.
        String[] sorted = products.clone(); // don't reorder the caller's array
        Arrays.sort(sorted); // compareTo is lexicographic, as the problem wants
        List<List<String>> suggestions = new ArrayList<>();
        int start = 0;
        for (int i = 1; i <= searchWord.length(); i++) {
            String prefix = searchWord.substring(0, i);
            // A longer prefix sorts at or after a shorter one, so search only from `start` on.
            start = lowerBound(sorted, prefix, start);
            List<String> three = new ArrayList<>();
            for (int j = start; j < Math.min(start + 3, sorted.length); j++) {
                if (sorted[j].startsWith(prefix)) three.add(sorted[j]);
            }
            suggestions.add(three);
        }
        return suggestions;
    }

    // The first index in [lo, a.length) whose string is >= key (a.length if there is none).
    private static int lowerBound(String[] a, String key, int lo) {
        int hi = a.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (a[mid].compareTo(key) < 0) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
