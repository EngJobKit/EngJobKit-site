import java.util.*;

class Solution {
    public boolean isSubsequence(String s, String t) {
        // Greedy: match each character of s with its FIRST possible copy in t. An earlier match
        // never leaves less of t for the rest of s, so no other way of matching can do better.
        int i = 0, j = 0; // i: the next character of s to find; j: the next character of t to read
        while (i < s.length() && j < t.length()) {
            if (s.charAt(i) == t.charAt(j)) {
                i++; // found s[i]: look for the next one from here on
            }
            j++; // t[j] is used or skipped; either way it is never looked at again
        }
        // True when every character of s was found (an empty s needs nothing from t).
        return i == s.length();
    }
}
