import java.util.*;

class Solution {
    public boolean isValidSudoku(String[][] board) {
        // seen[group][d] records whether digit d has appeared in that row, column or box yet.
        // The digits are 1 to 9, so a boolean array does the job of a set.
        boolean[][] rows = new boolean[9][10];
        boolean[][] cols = new boolean[9][10];
        boolean[][] boxes = new boolean[9][10];
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                String cell = board[r][c];
                if (cell.equals(".")) continue; // an empty cell can't clash with anything
                int d = cell.charAt(0) - '0';
                // Boxes are numbered 0 to 8, left to right, top to bottom.
                int box = (r / 3) * 3 + c / 3;
                if (rows[r][d] || cols[c][d] || boxes[box][d]) return false;
                rows[r][d] = cols[c][d] = boxes[box][d] = true;
            }
        }
        return true;
    }
}
