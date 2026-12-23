import java.util.*;

class Solution {
    public int findCheapestPrice(int n, int[][] flights, int src, int dst, int k) {
        // Bellman-Ford, limited by the number of flights. After t rounds, cost[c] is the cheapest
        // price to reach city c with at most t flights. Before any flight, only src is reachable.
        final int INF = Integer.MAX_VALUE;
        int[] cost = new int[n];
        Arrays.fill(cost, INF);
        cost[src] = 0;

        // At most k stops means at most k + 1 flights: one round per flight.
        for (int round = 0; round <= k; round++) {
            // Read last round's prices and write into a copy, so one round adds one flight and
            // never chains two.
            int[] next = cost.clone();
            boolean changed = false;
            for (int[] f : flights) {
                int from = f[0], to = f[1], price = f[2];
                // Skip unreached cities: INF + price would overflow to a negative number.
                if (cost[from] != INF && cost[from] + price < next[to]) {
                    next[to] = cost[from] + price;
                    changed = true;
                }
            }
            if (!changed) break; // nothing got cheaper, so more flights can't help either
            cost = next;
        }
        return cost[dst] == INF ? -1 : cost[dst];
    }
}
