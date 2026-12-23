import java.util.*;

class Solution {
    public void rotate(int[][] matrix) {
        // A quarter turn clockwise sends (r, c) to (c, n - 1 - r): a flip over the main
        // diagonal, (r, c) -> (c, r), followed by a left-right mirror, (c, r) -> (c, n - 1 - r).
        int n = matrix.length;
        // Transpose: swap each cell above the diagonal with its mirror. Starting c at r + 1
        // swaps each pair once; swapping every pair twice would undo it.
        for (int r = 0; r < n; r++) {
            for (int c = r + 1; c < n; c++) {
                int tmp = matrix[r][c];
                matrix[r][c] = matrix[c][r];
                matrix[c][r] = tmp;
            }
        }
        // Mirror each row: two pointers swap their way inwards.
        for (int[] row : matrix) {
            for (int lo = 0, hi = n - 1; lo < hi; lo++, hi--) {
                int tmp = row[lo];
                row[lo] = row[hi];
                row[hi] = tmp;
            }
        }
    }
}
