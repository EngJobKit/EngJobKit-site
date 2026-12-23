import java.util.*;

class Solution {
    public List<String> fullJustify(String[] words, int maxWidth) {
        List<String> lines = new ArrayList<>();
        int n = words.length;
        int i = 0;
        while (i < n) {
            // Phase 1, greedy packing: take words i..j-1 while they still fit with one space
            // between neighbours. `width` counts the letters plus those single spaces, and the
            // + 1 in the test is the space a new word needs before it.
            int j = i + 1;
            int width = words[i].length();
            while (j < n && width + 1 + words[j].length() <= maxWidth) {
                width += 1 + words[j].length();
                j++;
            }
            // Phase 2: turn those words into one line of exactly maxWidth characters.
            lines.add(buildLine(words, i, j, maxWidth, j == n));
            i = j;
        }
        return lines;
    }

    private static String buildLine(String[] words, int i, int j, int maxWidth, boolean last) {
        StringBuilder line = new StringBuilder(maxWidth);
        int gaps = j - i - 1;
        if (last || gaps == 0) {
            // The last line, and any line with a single word, is left-justified: single spaces,
            // then pad the right end. Checking this first also means we never divide by 0 gaps.
            for (int k = i; k < j; k++) {
                if (k > i) line.append(' ');
                line.append(words[k]);
            }
            while (line.length() < maxWidth) line.append(' ');
            return line.toString();
        }

        // Share the spaces as evenly as possible: every gap gets `each`, and the first `extra`
        // gaps (the leftmost ones) get one more, so the line comes out exactly maxWidth long.
        int letters = 0;
        for (int k = i; k < j; k++) letters += words[k].length();
        int spaces = maxWidth - letters;
        int each = spaces / gaps, extra = spaces % gaps;
        for (int k = i; k < j - 1; k++) {
            line.append(words[k]);
            int count = each + (k - i < extra ? 1 : 0);
            for (int s = 0; s < count; s++) line.append(' ');
        }
        line.append(words[j - 1]); // no gap after the last word
        return line.toString();
    }
}
