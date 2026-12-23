import java.util.*;

class Solution {
    public int[] findAnagrams(String s, String p) {
        int m = p.length(), n = s.length();
        // diff[c] = (count of c in the window) - (count of c in p); all 0 means an anagram.
        int[] diff = new int[26];
        for (int i = 0; i < m; i++) diff[p.charAt(i) - 'a']--;
        int off = 0; // how many letters have a nonzero diff
        for (int d : diff) if (d != 0) off++;
        // At most n - m + 1 starts can match: collect them in an array and trim it at the end.
        int[] found = new int[Math.max(0, n - m + 1)];
        int count = 0;
        for (int right = 0; right < n; right++) {
            // s[right] enters: its diff goes up by 1.
            int c = s.charAt(right) - 'a';
            if (diff[c] == 0) off++; // c was balanced and won't be
            if (++diff[c] == 0) off--; // c is balanced now
            if (right >= m) {
                // s[right - m] leaves, keeping the window at m letters: its diff goes down by 1.
                int d = s.charAt(right - m) - 'a';
                if (diff[d] == 0) off++;
                if (--diff[d] == 0) off--;
            }
            // Every count matches p's, which also means the window has exactly m letters.
            if (off == 0) found[count++] = right - m + 1;
        }
        return Arrays.copyOf(found, count);
    }
}
