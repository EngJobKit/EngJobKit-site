import java.util.*;

class Solution {
    public int shortestDistance(String[] wordsDict, String word1, String word2) {
        // The closest pair has no other copy of either word between them (that copy would make
        // a closer pair), so only consecutive occurrences need comparing. One pass, remembering
        // just the index of the most recent word1 or word2.
        int last = -1; // -1: neither word seen yet
        int best = wordsDict.length; // larger than any real distance
        for (int i = 0; i < wordsDict.length; i++) {
            String word = wordsDict[i];
            // Compare with equals: == would ask whether they are the same String object.
            if (word.equals(word1) || word.equals(word2)) {
                // Check last first: wordsDict[-1] would throw.
                if (last != -1 && !wordsDict[last].equals(word)) {
                    best = Math.min(best, i - last); // the other word, just before this one
                }
                // Either way this occurrence becomes the latest: it is at least as close to
                // everything still to come as the older one.
                last = i;
            }
        }
        return best;
    }
}
