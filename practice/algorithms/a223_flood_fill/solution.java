import java.util.*;

class Solution {
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    public int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int start = image[sr][sc];
        // Nothing would change, and without this check the fill would never end: a repainted
        // pixel would still match `start`.
        if (start == color) return image;

        int rows = image.length, cols = image[0].length;
        // Depth-first search with an explicit stack; repainting a pixel marks it as visited.
        image[sr][sc] = color;
        Deque<int[]> stack = new ArrayDeque<>();
        stack.push(new int[] {sr, sc});
        while (!stack.isEmpty()) {
            int[] cell = stack.pop();
            for (int[] step : STEPS) {
                int nr = cell[0] + step[0], nc = cell[1] + step[1];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the image
                if (image[nr][nc] == start) {
                    image[nr][nc] = color;  // repaint when pushed, so nothing is pushed twice
                    stack.push(new int[] {nr, nc});
                }
            }
        }
        return image;  // changed in place, and returned as the signature asks
    }
}
