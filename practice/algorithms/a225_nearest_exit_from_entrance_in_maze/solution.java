import java.util.*;

class Solution {
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public int nearestExit(String[][] maze, int[] entrance) {
        int rows = maze.length, cols = maze[0].length;

        // Breadth-first search from the entrance, one level at a time: `level` holds every cell
        // exactly `steps` moves away, so the first exit found is a nearest one.
        boolean[][] seen = new boolean[rows][cols];
        seen[entrance[0]][entrance[1]] = true;  // never "discovered", so never an exit
        List<int[]> level = List.of(entrance);
        int steps = 0;
        while (!level.isEmpty()) {
            steps++;  // every cell discovered from this level is `steps` moves away
            List<int[]> nextLevel = new ArrayList<>();
            for (int[] cell : level) {
                for (int[] step : STEPS) {
                    int nr = cell[0] + step[0], nc = cell[1] + step[1];
                    if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the grid
                    if (maze[nr][nc].equals("+") || seen[nr][nc]) continue;
                    if (nr == 0 || nr == rows - 1 || nc == 0 || nc == cols - 1) {
                        return steps;  // an empty border cell: the nearest exit
                    }
                    seen[nr][nc] = true;  // mark when discovered, so nothing is queued twice
                    nextLevel.add(new int[] {nr, nc});
                }
            }
            level = nextLevel;
        }
        return -1;  // the search ran out of cells without meeting the border
    }
}
