import java.util.*;

class Solution {
    public String minWindow(String s, String t) {
        // need[c]: how many more c's the window needs. Positive = still missing, 0 = exactly
        // enough, negative = spare copies (or a character t doesn't contain at all). English
        // letters have codes below 128, so an array indexed by the char replaces a hash map.
        int[] need = new int[128];
        for (char c : t.toCharArray()) need[c]++;
        // The total of the positive need values: the window covers t exactly when it is 0.
        // Tracking it saves comparing every count at every step.
        int missing = t.length();
        int bestStart = 0, bestLen = s.length() + 1; // longer than any real window: "none yet"
        int left = 0;
        for (int right = 0; right < s.length(); right++) {
            // Grow: s[right] enters the window.
            char entering = s.charAt(right);
            if (need[entering] > 0) missing--; // a character we still needed, not a spare
            need[entering]--;
            // Shrink while the window still covers t; each of these windows is a candidate.
            // Both pointers only move forwards, so the whole loop is O(s.length()).
            while (missing == 0) {
                if (right - left + 1 < bestLen) {
                    bestStart = left;
                    bestLen = right - left + 1;
                }
                char leaving = s.charAt(left);
                need[leaving]++;
                if (need[leaving] > 0) missing++; // it was needed: the window no longer covers t
                left++;
            }
        }
        // Copy the substring once at the end, and only if a window was found.
        return bestLen <= s.length() ? s.substring(bestStart, bestStart + bestLen) : "";
    }
}
