import java.util.*;

class Solution {
    // The half-open range [lo, hi) of a palindrome in s: it has hi - lo characters.
    private record Range(int lo, int hi) {}

    public String longestPalindrome(String s) {
        // Every palindrome grows outwards from its center, so try every center instead of
        // every substring. Keep the best as indices: calling substring() inside the loop would
        // copy characters on every step.
        int start = 0, end = 0; // the best palindrome so far is s.substring(start, end)
        for (int i = 0; i < s.length(); i++) {
            // Odd lengths are centered on s[i] ("aba"); even lengths on the gap after it ("abba").
            for (Range r : List.of(expand(s, i, i), expand(s, i, i + 1))) {
                if (r.hi() - r.lo() > end - start) {
                    start = r.lo();
                    end = r.hi();
                }
            }
        }
        return s.substring(start, end);
    }

    // Grow s[lo..hi] outwards while both ends match. Returns the range of the longest palindrome
    // around this center (empty if s[lo] and s[hi] differ).
    private Range expand(String s, int lo, int hi) {
        while (lo >= 0 && hi < s.length() && s.charAt(lo) == s.charAt(hi)) {
            lo--;
            hi++;
        }
        // The loop stops one step past the palindrome on each side.
        return new Range(lo + 1, hi);
    }
}
