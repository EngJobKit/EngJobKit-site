import java.util.*;

class Solution {
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public void solve(String[][] board) {
        int rows = board.length, cols = board[0].length;

        // Every "O" connected to the border survives. Start from all the border "O"s at once
        // and mark everything they reach as safe ("S").
        Deque<int[]> stack = new ArrayDeque<>();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                boolean onBorder = r == 0 || r == rows - 1 || c == 0 || c == cols - 1;
                if (onBorder && board[r][c].equals("O")) {
                    board[r][c] = "S";  // mark when pushed, so no cell is pushed twice
                    stack.push(new int[] {r, c});
                }
            }
        }

        // One search from all the border cells together, with an explicit stack: a region can
        // wind through the whole board, and recursion that deep overflows the call stack.
        while (!stack.isEmpty()) {
            int[] cell = stack.pop();
            for (int[] step : STEPS) {
                int nr = cell[0] + step[0], nc = cell[1] + step[1];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the board
                if (board[nr][nc].equals("O")) {
                    board[nr][nc] = "S";
                    stack.push(new int[] {nr, nc});
                }
            }
        }

        // An unmarked "O" never reached the border: capture it. Safe cells go back to "O".
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (board[r][c].equals("O")) board[r][c] = "X";
                else if (board[r][c].equals("S")) board[r][c] = "O";
            }
        }
    }
}
