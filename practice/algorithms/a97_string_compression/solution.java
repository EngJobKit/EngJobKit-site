import java.util.*;

class Solution {
    public int compress(String[] chars) {
        // Two indices over the same array: read scans the input group by group, and write is
        // where the next character of the output goes. A group of c characters compresses to at
        // most c characters, so write never passes read and nothing is overwritten unread.
        int write = 0, read = 0, n = chars.length;
        while (read < n) {
            String ch = chars[read];
            int start = read;
            // Each entry is a one-character String: compare with equals, not ==.
            while (read < n && chars[read].equals(ch)) read++; // find the end of this group
            int count = read - start;

            chars[write++] = ch;
            if (count > 1) {
                // One entry per digit: 12 is "1", "2".
                for (char digit : Integer.toString(count).toCharArray()) {
                    chars[write++] = String.valueOf(digit);
                }
            }
        }
        // The first write entries are the compressed form; the rest doesn't matter.
        return write;
    }
}
