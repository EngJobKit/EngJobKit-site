import java.util.*;

class Solution {
    public boolean closeStrings(String word1, String word2) {
        // A shortcut: no operation changes the length.
        if (word1.length() != word2.length()) return false;

        // Each word's letter counts, in 26 slots. Operation 1 only reorders, so these are all
        // that matter.
        int[] counts1 = new int[26], counts2 = new int[26];
        for (int i = 0; i < word1.length(); i++) {
            counts1[word1.charAt(i) - 'a']++;
            counts2[word2.charAt(i) - 'a']++;
        }

        // Invariant 1: the set of letters that occur. Operation 2 only swaps letters that are
        // both present, so no letter can appear or disappear.
        for (int i = 0; i < 26; i++) {
            if ((counts1[i] == 0) != (counts2[i] == 0)) return false;
        }

        // Invariant 2: the counts, ignoring which letter has which. Operation 2 hands them
        // around between letters but never changes them. The letter sets match, so both arrays
        // have the same number of zeros, and sorting lines up the real counts.
        Arrays.sort(counts1);
        Arrays.sort(counts2);
        return Arrays.equals(counts1, counts2);
    }
}
