import java.util.*;

class Solution {
    public int swimInWater(int[][] grid) {
        int n = grid.length;
        // Dijkstra where a route costs its highest square: the heap holds {earliest time you can
        // stand on the square, row, col}, and the square that floods first is expanded first.
        boolean[][] seen = new boolean[n][n];
        seen[0][0] = true;
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        heap.add(new int[] {grid[0][0], 0, 0}); // the start must flood first
        int[][] moves = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int time = top[0], r = top[1], c = top[2];
            if (r == n - 1 && c == n - 1) return time; // times come out in increasing order

            for (int[] m : moves) {
                int nr = r + m[0], nc = c + m[1];
                if (nr < 0 || nr >= n || nc < 0 || nc >= n || seen[nr][nc]) continue;
                // Entering costs only that square, and squares are popped in order of time, so
                // the first push already has the best time: marking on push is safe.
                seen[nr][nc] = true;
                heap.add(new int[] {Math.max(time, grid[nr][nc]), nr, nc});
            }
        }
        return -1; // never reached: in the end every square is under water
    }
}
