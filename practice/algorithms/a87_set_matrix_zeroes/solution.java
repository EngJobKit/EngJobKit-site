import java.util.*;

class Solution {
    public void setZeroes(int[][] matrix) {
        int rows = matrix.length, cols = matrix[0].length;
        // Row 0 and column 0 are the notebooks: matrix[0][c] == 0 means "clear column c" and
        // matrix[r][0] == 0 means "clear row r". The corner speaks for row 0 only, so column 0
        // keeps its own answer in a flag.
        boolean firstColHasZero = false;
        for (int r = 0; r < rows; r++) {
            if (matrix[r][0] == 0) firstColHasZero = true;
        }

        // Pass 1: note every zero outside column 0 in its row's and its column's notebook cell.
        for (int r = 0; r < rows; r++) {
            for (int c = 1; c < cols; c++) {
                if (matrix[r][c] == 0) {
                    matrix[r][0] = 0;
                    matrix[0][c] = 0;
                }
            }
        }

        // Pass 2: clear the inner cells the notebooks mark. The notebooks themselves go last.
        for (int r = 1; r < rows; r++) {
            for (int c = 1; c < cols; c++) {
                if (matrix[r][0] == 0 || matrix[0][c] == 0) matrix[r][c] = 0;
            }
        }

        if (matrix[0][0] == 0) Arrays.fill(matrix[0], 0); // row 0 had a zero
        if (firstColHasZero) {
            for (int r = 0; r < rows; r++) matrix[r][0] = 0; // column 0 had a zero
        }
    }
}
