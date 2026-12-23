import java.util.*;

class Solution {
    public int minCostConnectPoints(int[][] points) {
        // The graph is complete (every pair can be joined), so use Prim's algorithm with an array
        // of costs instead of a heap: O(n) per step, O(n^2) in all.
        int n = points.length;
        boolean[] inTree = new boolean[n];
        int[] cost = new int[n]; // cheapest link from each outside point into the tree
        Arrays.fill(cost, Integer.MAX_VALUE);
        cost[0] = 0; // start the tree at point 0, for free

        int total = 0;
        for (int step = 0; step < n; step++) {
            // The cheapest link out of the tree is always part of some minimum spanning tree.
            int u = -1;
            for (int v = 0; v < n; v++) {
                if (!inTree[v] && (u == -1 || cost[v] < cost[u])) u = v;
            }
            inTree[u] = true;
            total += cost[u];

            // Only the newcomer can offer the remaining points a cheaper link.
            for (int v = 0; v < n; v++) {
                if (inTree[v]) continue;
                int d = Math.abs(points[v][0] - points[u][0]) + Math.abs(points[v][1] - points[u][1]);
                if (d < cost[v]) cost[v] = d;
            }
        }
        return total;
    }
}
