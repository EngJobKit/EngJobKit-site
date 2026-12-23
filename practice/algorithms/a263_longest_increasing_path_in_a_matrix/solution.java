import java.util.*;

class Solution {
    public int longestIncreasingPath(int[][] matrix) {
        int rows = matrix.length, cols = matrix[0].length;
        // longest[r][c] = the longest increasing path that starts at (r, c):
        //     1 + the largest longest[] among the strictly larger neighbours (1 if there are none).
        int[][] longest = new int[rows][cols];

        // Every cell depends only on larger neighbours, so visit the cells from the largest value
        // down. Pack each cell as (value << 32) | index, so sorting plain longs orders them by
        // value. The values are below 2^31, so value << 32 still fits in a long.
        long[] cells = new long[rows * cols];
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                cells[r * cols + c] = ((long) matrix[r][c] << 32) | (r * cols + c);
            }
        }
        Arrays.sort(cells);

        int[][] steps = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        int answer = 0;
        for (int k = cells.length - 1; k >= 0; k--) { // largest value first
            int index = (int) (cells[k] & 0xFFFFFFFFL);
            int r = index / cols, c = index % cols;
            int best = 1;
            for (int[] s : steps) {
                int nr = r + s[0], nc = c + s[1];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && matrix[nr][nc] > matrix[r][c]) {
                    best = Math.max(best, 1 + longest[nr][nc]); // already final: a larger value
                }
            }
            longest[r][c] = best;
            answer = Math.max(answer, best);
        }
        // No recursion, so even a path that snakes through all 40,000 cells can't overflow the
        // stack, which a recursive search would in the browser.
        return answer;
    }
}
