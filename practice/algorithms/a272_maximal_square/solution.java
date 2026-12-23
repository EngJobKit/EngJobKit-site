import java.util.*;

class Solution {
    public int maximalSquare(String[][] matrix) {
        // side(r, c) = the side of the largest all-"1" square whose bottom-right corner is (r, c):
        // 1 + min(above, left, up-left) for a "1" cell, 0 for a "0" cell.
        // One row of values is enough. side[c + 1] holds column c (side[0] is a zero column left
        // of the grid); before it is overwritten it is the value above, side[c] is already the
        // value to the left, and upLeft is the old side[c], saved before it changed.
        int cols = matrix[0].length;
        int[] side = new int[cols + 1];
        int best = 0;

        for (String[] row : matrix) {
            int upLeft = 0; // left of column 0 is outside the grid
            for (int c = 0; c < cols; c++) {
                int above = side[c + 1];
                // Each cell is a one-character String: compare its char, not the reference.
                if (row[c].charAt(0) == '1') {
                    side[c + 1] = 1 + Math.min(above, Math.min(side[c], upLeft));
                    best = Math.max(best, side[c + 1]);
                } else {
                    side[c + 1] = 0;
                }
                upLeft = above;
            }
        }
        return best * best; // the area, not the side
    }
}
