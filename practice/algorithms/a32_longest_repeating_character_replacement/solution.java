import java.util.*;

class Solution {
    public int characterReplacement(String s, int k) {
        // A window works if we keep its most frequent letter and change the rest:
        // length - top count <= k.
        int[] count = new int[26]; // letters A..Z in the window s[left..right]
        // The highest count any letter has reached in the window so far. It is never lowered:
        // a window longer than the best needs some letter to appear more than maxFreq times,
        // and at that moment maxFreq is updated to an exact count.
        int maxFreq = 0;
        int left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            int c = s.charAt(right) - 'A';
            count[c]++;
            maxFreq = Math.max(maxFreq, count[c]); // only c's count went up
            if (right - left + 1 - maxFreq > k) {
                // Too many changes for a longer window: slide instead of growing (left and
                // right both move one step), so the length stays at the best found so far.
                count[s.charAt(left) - 'A']--;
                left++;
            }
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
