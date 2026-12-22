import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        // A sliding window s[start..end] that never contains a repeated character.
        // lastSeen remembers where each character last appeared (anywhere, not only inside the
        // window), so on a repeat we can jump start straight past the earlier copy. The input is
        // ASCII (codes below 128), so an array indexed by the char replaces a hash map.
        int[] lastSeen = new int[128];
        Arrays.fill(lastSeen, -1); // -1: not seen yet (the default 0 would mean "at index 0")
        int start = 0;
        int best = 0;
        for (int end = 0; end < s.length(); end++) {
            char c = s.charAt(end);
            // Only a copy at or after start is inside the window. An older one ("abba": the
            // first a, seen again at the end) is already outside, and start must not go back.
            if (lastSeen[c] >= start) start = lastSeen[c] + 1;
            lastSeen[c] = end;
            best = Math.max(best, end - start + 1); // + 1: start == end is one character
        }
        return best;
    }
}
