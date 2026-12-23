import java.util.*;

class Solution {
    private static final int EMPTY = Integer.MAX_VALUE;  // 2147483647: a room not reached (yet)
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public void wallsAndGates(int[][] rooms) {
        int rows = rooms.length, cols = rooms[0].length;

        // Multi-source breadth-first search: every gate starts in the queue at distance 0, so
        // rooms come out in order of distance from their nearest gate.
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (rooms[r][c] == 0) queue.add(new int[] {r, c});
            }
        }

        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            int r = cell[0], c = cell[1];
            for (int[] step : STEPS) {
                int nr = r + step[0], nc = c + step[1];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the plan
                // Only a room no search has reached: walls and gates never change, and a room
                // that has a distance got it from a gate at least as close.
                if (rooms[nr][nc] == EMPTY) {
                    rooms[nr][nc] = rooms[r][c] + 1;  // the grid itself stores the distances
                    queue.add(new int[] {nr, nc});
                }
            }
        }
        // Rooms no gate can reach still hold EMPTY, as required.
    }
}
