import java.util.*;

class Solution {
    private static boolean isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

    public int maxVowels(String s, int k) {
        int count = 0; // vowels in the window s[right - k + 1 .. right]
        int best = 0;
        for (int right = 0; right < s.length(); right++) {
            if (isVowel(s.charAt(right))) count++; // s[right] enters the window
            if (right >= k && isVowel(s.charAt(right - k))) count--; // s[right - k] leaves it
            if (right >= k - 1) { // the window is full: it is a real candidate
                best = Math.max(best, count);
                if (best == k) return k; // all vowels: no window can do better
            }
        }
        return best;
    }
}
