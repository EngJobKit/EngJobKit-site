import java.util.*;

class Solution {
    private int n;
    private int[] queens;  // queens[r] = the column of the queen in row r
    // The lines that queens already occupy. A diagonal going down to the right keeps row - col
    // fixed (shifted by n - 1 so it indexes from 0); one going down to the left keeps row + col.
    private boolean[] cols, diagonals, antiDiagonals;
    private List<List<String>> boards;

    public List<List<String>> solveNQueens(int n) {
        this.n = n;
        queens = new int[n];
        cols = new boolean[n];
        diagonals = new boolean[2 * n - 1];
        antiDiagonals = new boolean[2 * n - 1];
        boards = new ArrayList<>();
        place(0);  // each row holds exactly one queen, so the search goes row by row
        return boards;
    }

    // Fill rows row..n-1 with queens, given the queens already in the rows above.
    private void place(int row) {
        if (row == n) {
            // Every row has a queen and none attacks another: write the board out.
            List<String> board = new ArrayList<>(n);
            for (int c : queens) {
                char[] line = new char[n];
                Arrays.fill(line, '.');
                line[c] = 'Q';
                board.add(new String(line));
            }
            boards.add(board);
            return;
        }
        for (int col = 0; col < n; col++) {
            int d = row - col + n - 1, a = row + col;
            if (cols[col] || diagonals[d] || antiDiagonals[a]) continue;  // attacked
            queens[row] = col;  // choose (the next placement in this row overwrites it)
            cols[col] = diagonals[d] = antiDiagonals[a] = true;
            place(row + 1);  // explore
            cols[col] = diagonals[d] = antiDiagonals[a] = false;  // un-choose
        }
    }
}
