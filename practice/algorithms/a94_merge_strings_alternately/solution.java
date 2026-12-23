import java.util.*;

class Solution {
    public String mergeAlternately(String word1, String word2) {
        // One index walks both words together. At each step take word1's letter, then word2's,
        // skipping a word once it has run out. The loop runs until the longer word is used up.
        // A StringBuilder appends in amortized O(1); String += would copy the string every time.
        StringBuilder merged = new StringBuilder(word1.length() + word2.length());
        int steps = Math.max(word1.length(), word2.length());
        for (int i = 0; i < steps; i++) {
            if (i < word1.length()) merged.append(word1.charAt(i));
            if (i < word2.length()) merged.append(word2.charAt(i));
        }
        return merged.toString();
    }
}
