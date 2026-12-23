import java.util.*;

class Solution {
    public int longestPalindrome(String s) {
        // A palindrome is pairs of equal letters, mirrored, plus at most one middle letter.
        // Count each letter. 'A'..'Z' and 'a'..'z' are all below 128, so an array indexed by
        // the char itself is the table.
        int[] counts = new int[128];
        for (int i = 0; i < s.length(); i++) counts[s.charAt(i)]++;

        int length = 0;
        boolean hasLeftover = false;
        for (int c : counts) {
            length += c / 2 * 2; // every pair of this letter: one copy on each side
            if (c % 2 == 1) hasLeftover = true; // an odd count leaves one copy unpaired
        }

        // One unpaired letter, from any letter with an odd count, can sit in the middle.
        return hasLeftover ? length + 1 : length;
    }
}
