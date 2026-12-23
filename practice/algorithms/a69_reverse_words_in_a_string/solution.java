import java.util.*;

class Solution {
    public String reverseWords(String s) {
        // A String can't change, so work on a char[] copy: the mutable buffer the in-place
        // follow-up has in mind.
        char[] chars = s.toCharArray();
        int n = chars.length;

        // Step 1: reverse everything. The words are now in the right order, each spelled
        // backwards: "make it so" -> "os ti ekam".
        reverse(chars, 0, n - 1);

        // Step 2: copy each word forward to `write`, with exactly one space before every word
        // but the first, and reverse it back as soon as it is copied. `write` never passes
        // `read`, so nothing is overwritten before it has been read.
        int write = 0, read = 0;
        while (read < n) {
            if (chars[read] == ' ') {
                read++; // extra spaces are simply skipped
                continue;
            }
            if (write > 0) chars[write++] = ' '; // the single separator before this word
            int start = write;
            while (read < n && chars[read] != ' ') chars[write++] = chars[read++];
            reverse(chars, start, write - 1); // fix this word's spelling
        }

        // Everything from `write` on is leftover characters.
        return new String(chars, 0, write);
    }

    // Two pointers from both ends, swapping until they meet.
    private static void reverse(char[] chars, int lo, int hi) {
        while (lo < hi) {
            char tmp = chars[lo];
            chars[lo++] = chars[hi];
            chars[hi--] = tmp;
        }
    }
}
