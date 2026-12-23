import java.util.*;

class Solution {
    public String reverseVowels(String s) {
        // Strings are immutable, so swap inside a char array and build one String at the end.
        char[] chars = s.toCharArray();
        // Two pointers from both ends, as when reversing an array, except that each one skips
        // over characters that aren't vowels.
        int lo = 0, hi = chars.length - 1;
        while (lo < hi) {
            if (!isVowel(chars[lo])) {
                lo++;
            } else if (!isVowel(chars[hi])) {
                hi--;
            } else {
                char tmp = chars[lo];
                chars[lo] = chars[hi];
                chars[hi] = tmp;
                lo++;
                hi--;
            }
        }
        return new String(chars);
    }

    // Both cases count; y doesn't.
    private boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) >= 0;
    }
}
