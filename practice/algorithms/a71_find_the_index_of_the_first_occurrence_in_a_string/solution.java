import java.util.*;

class Solution {
    public int strStr(String haystack, String needle) {
        // Knuth-Morris-Pratt: scan haystack once, never moving back. j counts how many characters
        // of needle match the text ending at haystack[i].
        int m = needle.length();
        int[] lps = prefixTable(needle);
        int j = 0;
        for (int i = 0; i < haystack.length(); i++) {
            char ch = haystack.charAt(i);
            // Mismatch after a partial match: the text just matched is needle[0..j), so the
            // longest shorter match still alive is its longest border, lps[j - 1].
            while (j > 0 && ch != needle.charAt(j)) j = lps[j - 1];
            if (ch == needle.charAt(j)) j++;
            if (j == m) return i - m + 1; // the match ends at i
        }
        return -1;
    }

    // lps[k] is the length of the longest proper prefix of needle[0..k] that is also a suffix of
    // it. Built with the same loop as the search, matching needle against itself.
    private static int[] prefixTable(String needle) {
        int[] lps = new int[needle.length()];
        int length = 0; // the border of the prefix before k
        for (int k = 1; k < needle.length(); k++) {
            char ch = needle.charAt(k);
            while (length > 0 && ch != needle.charAt(length)) length = lps[length - 1];
            if (ch == needle.charAt(length)) length++;
            lps[k] = length;
        }
        return lps;
    }
}
