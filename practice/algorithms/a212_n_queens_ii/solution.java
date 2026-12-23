import java.util.*;

class Solution {
    private int full;  // one bit per column: bit c stands for column c

    public int totalNQueens(int n) {
        full = (1 << n) - 1;
        return count(0, 0, 0);
    }

    // The number of ways to fill the remaining rows. Each mask marks the columns of the current
    // row that the queens above attack: along a column, or along either diagonal.
    private int count(int cols, int down, int up) {
        if (cols == full) return 1;  // every column has its queen: one placement
        int total = 0;
        int free = ~(cols | down | up) & full;  // the safe squares in this row
        while (free != 0) {
            int bit = free & -free;  // the lowest safe column
            free ^= bit;
            // Next row: a down-right diagonal reaches one column further right (<< 1), a
            // down-left one a column further left (>> 1). The masks are passed by value, so
            // there is nothing to undo.
            total += count(cols | bit, ((down | bit) << 1) & full, (up | bit) >> 1);
        }
        return total;
    }
}
