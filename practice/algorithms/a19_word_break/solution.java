import java.util.*;

class Solution {
    public boolean wordBreak(String s, String[] wordDict) {
        // O(1) average lookups instead of scanning an array.
        Set<String> words = new HashSet<>(Arrays.asList(wordDict));
        // Only these lengths can possibly be words. A TreeSet iterates in increasing order.
        Set<Integer> lengths = new TreeSet<>();
        for (String word : words) lengths.add(word.length());
        int n = s.length();

        // ok[i] is true when the rest of the string, from i on, splits into words. Whatever words
        // came before position i, this is the only question left, so one index is the state.
        boolean[] ok = new boolean[n + 1]; // all false to start with
        ok[n] = true; // the empty rest is a complete split: the base case

        // Each ok[i] depends only on later positions, so fill from the end towards the front.
        for (int i = n - 1; i >= 0; i--) {
            for (int length : lengths) {
                int j = i + length;
                if (j > n) break; // sorted: this length and all longer ones run past the end
                // The letters i to j - 1 are a word and the rest after them splits: then the rest
                // from i splits. Checking ok[j] first skips building the substring (which copies
                // its characters) when the rest is hopeless.
                if (ok[j] && words.contains(s.substring(i, j))) {
                    ok[i] = true;
                    break; // one way is enough
                }
            }
        }
        return ok[0];
    }
}
