import java.util.*;

class Solution {
    public int networkDelayTime(int[][] times, int n, int k) {
        // graph.get(u) lists {v, w}: a message at u reaches v w milliseconds later. Servers are
        // numbered 1..n, so slot 0 is unused.
        List<List<int[]>> graph = new ArrayList<>();
        for (int i = 0; i <= n; i++) graph.add(new ArrayList<>());
        for (int[] t : times) graph.get(t[0]).add(new int[] {t[1], t[2]});

        // Dijkstra with a min-heap of {time, server}. A server is final when it is popped.
        final int INF = Integer.MAX_VALUE;
        int[] dist = new int[n + 1];
        Arrays.fill(dist, INF);
        dist[k] = 0;
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        heap.add(new int[] {0, k});
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int time = top[0], server = top[1];
            if (time > dist[server]) continue; // stale: a faster time was handled already
            for (int[] edge : graph.get(server)) {
                int next = edge[0], arrival = time + edge[1]; // at most 10^4 * 10^4: fits an int
                if (arrival < dist[next]) {
                    dist[next] = arrival;
                    heap.add(new int[] {arrival, next}); // the old entry for next goes stale
                }
            }
        }

        // Everyone has the message when the last server gets it.
        int latest = 0;
        for (int v = 1; v <= n; v++) {
            if (dist[v] == INF) return -1;
            latest = Math.max(latest, dist[v]);
        }
        return latest;
    }
}
