import java.util.*;

class Solution {
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public int[][] updateMatrix(int[][] mat) {
        int rows = mat.length, cols = mat[0].length;

        // dist[r][c]: the answer, or -1 while no search has reached the cell. Every 0 starts in
        // the queue at distance 0: one breadth-first search from all the 0s at once.
        int[][] dist = new int[rows][cols];
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (mat[r][c] == 0) {
                    queue.add(new int[] {r, c});
                } else {
                    dist[r][c] = -1;
                }
            }
        }

        // Cells leave the queue in order of distance from the nearest 0, so the first visit to
        // a cell comes along a shortest path.
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            int r = cell[0], c = cell[1];
            for (int[] step : STEPS) {
                int nr = r + step[0], nc = c + step[1];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the matrix
                if (dist[nr][nc] == -1) {
                    dist[nr][nc] = dist[r][c] + 1;  // set when queued: final, and marks it seen
                    queue.add(new int[] {nr, nc});
                }
            }
        }
        return dist;
    }
}
