import java.util.*;

class Solution {
    public int minPathSum(int[][] grid) {
        // The last step into a cell comes from above or from the left, so
        //     cheapest(r, c) = grid[r][c] + min(cheapest(r - 1, c), cheapest(r, c - 1)).
        // Row r reads only row r - 1, so one array is enough: cost[c] still holds the value from
        // the row above until we overwrite it, and cost[c - 1] already holds the one to the left.
        int n = grid[0].length;
        int[] cost = new int[n];

        // Row 0 can only be reached from the left: running sums.
        cost[0] = grid[0][0];
        for (int c = 1; c < n; c++) {
            cost[c] = cost[c - 1] + grid[0][c];
        }

        for (int r = 1; r < grid.length; r++) {
            cost[0] += grid[r][0]; // the first column can only be reached from above
            for (int c = 1; c < n; c++) {
                cost[c] = Math.min(cost[c], cost[c - 1]) + grid[r][c];
            }
        }
        return cost[n - 1];
    }
}
