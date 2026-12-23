import java.util.*;

class Solution {
    // The digits used in each row, column and 3 x 3 box, as bitmasks: bit d is set when digit d
    // is there. Cell (r, c) is in box (r / 3) * 3 + c / 3.
    private int[] rows, cols, boxes;
    private int[] empty;  // the cells still to fill, as r * 9 + c: empty[0..count) are unfilled
    private int count;
    private String[][] board;

    public void solveSudoku(String[][] board) {
        this.board = board;
        rows = new int[9];
        cols = new int[9];
        boxes = new int[9];
        empty = new int[81];
        count = 0;
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                if (board[r][c].equals(".")) {
                    empty[count++] = r * 9 + c;
                } else {
                    int bit = 1 << (board[r][c].charAt(0) - '0');
                    rows[r] |= bit;
                    cols[c] |= bit;
                    boxes[(r / 3) * 3 + c / 3] |= bit;
                }
            }
        }
        solve();
    }

    // Fill every empty cell and return true, or return false with everything as it was.
    private boolean solve() {
        if (count == 0) return true;
        // Fill the most constrained cell next: the one with the fewest digits left.
        int best = 0, bestOptions = 0, fewest = 10;
        for (int i = 0; i < count; i++) {
            int r = empty[i] / 9, c = empty[i] % 9;
            int options = ~(rows[r] | cols[c] | boxes[(r / 3) * 3 + c / 3]) & 0x3FE;  // bits 1-9
            int k = Integer.bitCount(options);
            if (k < fewest) {
                best = i;
                bestOptions = options;
                fewest = k;
                if (k <= 1) break;  // forced, or a dead end: nothing beats it
            }
        }
        // Swap the cell to the end of the unfilled part and shrink it; count++ puts it back.
        int cell = empty[best];
        empty[best] = empty[count - 1];
        empty[count - 1] = cell;
        count--;
        int r = cell / 9, c = cell % 9, b = (r / 3) * 3 + c / 3;
        for (int options = bestOptions; options != 0; options &= options - 1) {
            int bit = options & -options;  // the smallest digit left
            rows[r] |= bit;
            cols[c] |= bit;
            boxes[b] |= bit;
            board[r][c] = String.valueOf(Integer.numberOfTrailingZeros(bit));
            if (solve()) return true;  // stop: going on would undo the solution
            rows[r] ^= bit;
            cols[c] ^= bit;
            boxes[b] ^= bit;
        }
        board[r][c] = ".";  // no digit works: an earlier choice was wrong
        count++;
        return false;
    }
}
