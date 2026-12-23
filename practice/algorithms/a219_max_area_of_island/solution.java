import java.util.*;

class Solution {
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public int maxAreaOfIsland(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        // seen[r][c]: some island's search has already counted this cell.
        boolean[][] seen = new boolean[rows][cols];
        int best = 0;  // no land at all leaves the answer at 0

        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1 || seen[r][c]) continue;  // water, or already measured

                // The first cell of a new island: search it, counting cells as they are popped.
                // An explicit stack, not recursion, which an island covering the grid would
                // overflow.
                seen[r][c] = true;
                Deque<int[]> stack = new ArrayDeque<>();
                stack.push(new int[] {r, c});
                int area = 0;
                while (!stack.isEmpty()) {
                    int[] cell = stack.pop();
                    area++;
                    for (int[] step : STEPS) {
                        int nr = cell[0] + step[0], nc = cell[1] + step[1];
                        if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the map
                        if (grid[nr][nc] == 1 && !seen[nr][nc]) {
                            seen[nr][nc] = true;  // mark when pushed: no cell is pushed twice
                            stack.push(new int[] {nr, nc});
                        }
                    }
                }
                best = Math.max(best, area);  // the island is complete: compare it once
            }
        }
        return best;
    }
}
