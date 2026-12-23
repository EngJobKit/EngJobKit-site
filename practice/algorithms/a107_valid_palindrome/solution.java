import java.util.*;

class Solution {
    public boolean isPalindrome(String s) {
        // Compare s with its own reverse without building a cleaned copy: one pointer walks in from
        // each end, and characters that don't count are skipped instead of removed.
        int lo = 0, hi = s.length() - 1;
        while (lo < hi) {
            char left = s.charAt(lo), right = s.charAt(hi);
            if (!Character.isLetterOrDigit(left)) {
                lo++; // a space or punctuation on the left: skip it, compare nothing
            } else if (!Character.isLetterOrDigit(right)) {
                hi--; // the same on the right
            } else if (Character.toLowerCase(left) != Character.toLowerCase(right)) {
                return false; // two characters that should mirror each other differ
            } else {
                lo++; // this pair matches; move on to the next pair inwards
                hi--;
            }
        }
        // The pointers met: every pair matched. A string with no letters or digits is a palindrome.
        return true;
    }
}
