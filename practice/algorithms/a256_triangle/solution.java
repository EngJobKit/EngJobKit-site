import java.util.*;

class Solution {
    public int minimumTotal(int[][] triangle) {
        // best(i, j) = the cheapest path from (i, j) down to the bottom row:
        //   best(i, j) = triangle[i][j] + min(best(i + 1, j), best(i + 1, j + 1)).
        // Working from the bottom up, each row reads only the row below, so one array is enough.
        // Row i of the jagged array has i + 1 entries.
        int n = triangle.length;
        int[] best = triangle[n - 1].clone(); // a copy: the input stays untouched
        for (int i = n - 2; i >= 0; i--) {
            for (int j = 0; j <= i; j++) {
                // best[j] and best[j + 1] still hold row i + 1; later j's read only best[j + 1..].
                best[j] = triangle[i][j] + Math.min(best[j], best[j + 1]);
            }
        }
        return best[0];
    }
}
