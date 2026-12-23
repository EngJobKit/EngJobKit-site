import java.util.*;

class Solution {
    public int[] findSubstring(String s, String[] words) {
        int w = words[0].length(), k = words.length, n = s.length();
        Map<String, Integer> need = new HashMap<>(); // copies of each word a match contains
        for (String word : words) need.merge(word, 1, Integer::sum);
        List<Integer> result = new ArrayList<>();
        // Starts with the same remainder mod w share their cut points, so each offset is one
        // sliding window over a sequence of whole words.
        for (int offset = 0; offset < w; offset++) {
            Map<String, Integer> have = new HashMap<>(); // the words in the window
            int count = 0; // how many words the window holds
            int left = offset;
            for (int right = offset; right + w <= n; right += w) {
                String word = s.substring(right, right + w);
                Integer needed = need.get(word);
                if (needed == null) {
                    // No match can contain this piece: empty the window and restart after it.
                    have.clear();
                    count = 0;
                    left = right + w;
                    continue;
                }
                have.merge(word, 1, Integer::sum);
                count++;
                // One copy too many: drop words from the left until this word fits again.
                while (have.get(word) > needed) {
                    have.merge(s.substring(left, left + w), -1, Integer::sum);
                    count--;
                    left += w;
                }
                // k words, none above its need: since both totals are k, every count is exact.
                if (count == k) {
                    result.add(left);
                    // Drop the first word so the window can move on (matches may overlap).
                    have.merge(s.substring(left, left + w), -1, Integer::sum);
                    count--;
                    left += w;
                }
            }
        }
        return result.stream().mapToInt(Integer::intValue).toArray();
    }
}
