import java.util.*;

class Solution {
    public boolean checkInclusion(String s1, String s2) {
        int m = s1.length(), n = s2.length();
        if (m > n) return false; // no substring of s2 is long enough
        // need[c]: how many more c's the window needs to match s1. Positive = still missing,
        // 0 = exactly enough, negative = too many (a letter s1 lacks goes negative at once).
        int[] need = new int[26];
        for (int i = 0; i < m; i++) need[s1.charAt(i) - 'a']++;
        // The total of the positive need values: how many of s1's letters the window lacks.
        int missing = m;
        for (int right = 0; right < n; right++) {
            int c = s2.charAt(right) - 'a';
            if (need[c] > 0) missing--; // a letter we still needed, not a spare
            need[c]--;
            // Keep the window at m letters: once it is longer, s2[right - m] leaves.
            if (right >= m) {
                int d = s2.charAt(right - m) - 'a';
                need[d]++;
                if (need[d] > 0) missing++; // it was needed: the window is now short of d
            }
            // m letters that include all of s1's letters have room for nothing else.
            if (missing == 0) return true;
        }
        return false;
    }
}
