import java.util.*;

class Solution {
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public boolean exist(String[][] board, String word) {
        for (int r = 0; r < board.length; r++) {
            for (int c = 0; c < board[0].length; c++) {
                if (search(board, word, r, c, 0)) return true;  // any cell can be the start
            }
        }
        return false;
    }

    // Can word from index k on be spelled by a walk from (r, c) that avoids the cells in use?
    private boolean search(String[][] board, String word, int r, int c, int k) {
        // Check the letter first: a mismatch cuts off every walk that goes on from here.
        // A cell on the current walk holds "#", which no letter equals, so it fails too.
        if (board[r][c].charAt(0) != word.charAt(k)) return false;
        if (k == word.length() - 1) return true;  // that was the last letter
        String letter = board[r][c];
        board[r][c] = "#";  // choose: this cell is in use for the rest of the walk
        boolean found = false;
        for (int[] step : STEPS) {
            int nr = r + step[0], nc = c + step[1];
            boolean inside = nr >= 0 && nr < board.length && nc >= 0 && nc < board[0].length;
            if (inside && search(board, word, nr, nc, k + 1)) {
                found = true;
                break;  // one way is enough
            }
        }
        board[r][c] = letter;  // un-choose, found or not: another walk may need this cell
        return found;
    }
}
