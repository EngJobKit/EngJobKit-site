import java.util.*;

class Solution {
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public int orangesRotting(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;

        // Every rotten orange is a source; count the fresh ones to know when the rot is done.
        int fresh = 0;
        List<int[]> wave = new ArrayList<>();  // the oranges that turned rotten most recently
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 1) fresh++;
                else if (grid[r][c] == 2) wave.add(new int[] {r, c});
            }
        }

        // Multi-source breadth-first search, one wave per minute.
        int minutes = 0;
        while (!wave.isEmpty() && fresh > 0) {
            List<int[]> nextWave = new ArrayList<>();
            for (int[] cell : wave) {
                for (int[] step : STEPS) {
                    int nr = cell[0] + step[0], nc = cell[1] + step[1];
                    if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the crate
                    if (grid[nr][nc] == 1) {
                        grid[nr][nc] = 2;  // rot it now, so no other orange of this wave adds it
                        fresh--;
                        nextWave.add(new int[] {nr, nc});
                    }
                }
            }
            wave = nextWave;
            minutes++;  // this minute's wave has spread
        }

        // Fresh oranges left once the waves run out can never rot.
        return fresh == 0 ? minutes : -1;
    }
}
