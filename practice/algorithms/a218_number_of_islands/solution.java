import java.util.*;

class Solution {
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public int numIslands(String[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int islands = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                // Water, or land that an earlier island's search already sank.
                if (!grid[r][c].equals("1")) continue;

                // Land that no earlier search reached: the first cell of a new island.
                islands++;

                // Flood the whole island and sink it ("1" -> "0"), so the scan never counts its
                // cells again. An explicit stack, not recursion: one island can fill the whole
                // grid, and recursion that deep overflows the call stack.
                grid[r][c] = "0";
                Deque<int[]> stack = new ArrayDeque<>();
                stack.push(new int[] {r, c});
                while (!stack.isEmpty()) {
                    int[] cell = stack.pop();
                    for (int[] step : STEPS) {
                        int nr = cell[0] + step[0], nc = cell[1] + step[1];
                        if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the map
                        if (grid[nr][nc].equals("1")) {
                            grid[nr][nc] = "0";  // sink when pushed, so no cell is pushed twice
                            stack.push(new int[] {nr, nc});
                        }
                    }
                }
            }
        }
        return islands;
    }
}
