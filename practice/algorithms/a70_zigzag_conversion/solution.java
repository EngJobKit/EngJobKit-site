import java.util.*;

class Solution {
    public String convert(String s, int numRows) {
        // One row: there is no zigzag, and the row index below could never turn around (row 0
        // would be both the top and the bottom). At least as many rows as characters: they all
        // sit in the first column, top to bottom. Either way, reading by rows gives s back.
        if (numRows == 1 || numRows >= s.length()) return s;

        // Columns never matter, only rows: one builder per row, filled in the order of s.
        StringBuilder[] rows = new StringBuilder[numRows];
        for (int r = 0; r < numRows; r++) rows[r] = new StringBuilder();
        int row = 0, step = 1; // start at the top, moving down
        for (int i = 0; i < s.length(); i++) {
            rows[row].append(s.charAt(i));
            // Turn around after placing a character on the top or the bottom row.
            if (row == 0) step = 1;
            else if (row == numRows - 1) step = -1;
            row += step;
        }

        // Read the rows top to bottom.
        StringBuilder out = new StringBuilder(s.length());
        for (StringBuilder r : rows) out.append(r);
        return out.toString();
    }
}
