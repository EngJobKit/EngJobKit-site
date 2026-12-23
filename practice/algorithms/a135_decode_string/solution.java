import java.util.*;

class Solution {
    public String decodeString(String s) {
        // Decode everything into one StringBuilder. A group's text is complete only at its ']',
        // and by then every group inside it has already been written out in full. So at '['
        // remember where the group's text starts and how many times to write it; at ']' the
        // text is out.substring(start), which is there once already: add k - 1 more copies.
        StringBuilder out = new StringBuilder();
        Deque<int[]> opened = new ArrayDeque<>(); // for each open '[': {start in out, count k}
        int k = 0; // the count being read, digit by digit ("12[" has two digits)
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c >= '0' && c <= '9') {
                k = k * 10 + (c - '0');
            } else if (c == '[') {
                opened.push(new int[] {out.length(), k});
                k = 0; // ready for the next count
            } else if (c == ']') {
                int[] group = opened.pop(); // the last group opened is the first to close
                if (group[1] > 1) { // a count of 1 leaves the text as it is
                    String text = out.substring(group[0]);
                    for (int copy = 1; copy < group[1]; copy++) out.append(text);
                }
            } else {
                out.append(c); // a letter goes straight to the output
            }
        }
        return out.toString();
    }
}
