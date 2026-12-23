import java.util.*;

class Solution {
    public int lengthOfLastWord(String s) {
        // Only the end of the string matters, so read it backwards: the last word is the first
        // word met from the right. No split, no copy of the string: O(1) extra space.
        int i = s.length() - 1;

        // Phase 1: skip the trailing spaces. There is at least one word, so a letter stops this
        // loop before i runs off the start.
        while (s.charAt(i) == ' ') i--;
        int end = i; // the last character of the last word

        // Phase 2: walk left over the word, until a space or the start of the string. The
        // bounds check must come first, or charAt(-1) throws.
        while (i >= 0 && s.charAt(i) != ' ') i--;

        // The word is s[i + 1 .. end], so its length is end - i (i may be -1 here).
        return end - i;
    }
}
