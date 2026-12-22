import java.util.*;

class Solution {
    // The 8 moves from a cell: the 4 sides and the 4 diagonals.
    private static final int[][] STEPS = {
        {-1, -1}, {-1, 0}, {-1, 1}, {0, -1}, {0, 1}, {1, -1}, {1, 0}, {1, 1}
    };

    private record Cell(int r, int c) {}

    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        // A clear path starts and ends on clear cells.
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;

        // Breadth-first search, one level at a time: `level` holds every cell whose shortest
        // path from the start has exactly `length` cells. The first level that contains the
        // bottom-right cell gives the answer.
        boolean[][] seen = new boolean[n][n];
        seen[0][0] = true;
        List<Cell> level = List.of(new Cell(0, 0));
        int length = 1; // the path to the start is just the start: one cell
        while (!level.isEmpty()) {
            List<Cell> nextLevel = new ArrayList<>();
            for (Cell cell : level) {
                if (cell.r() == n - 1 && cell.c() == n - 1) return length;
                for (int[] step : STEPS) {
                    int nr = cell.r() + step[0], nc = cell.c() + step[1];
                    boolean inside = 0 <= nr && nr < n && 0 <= nc && nc < n;
                    if (inside && grid[nr][nc] == 0 && !seen[nr][nc]) {
                        // Mark when discovered, not when processed: another cell of this level
                        // may share this neighbour, and must not add it a second time.
                        seen[nr][nc] = true;
                        nextLevel.add(new Cell(nr, nc));
                    }
                }
            }
            level = nextLevel;
            length++;
        }
        // The levels ran out without reaching the end: it is walled off.
        return -1;
    }
}
