#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int networkDelayTime(vector<vector<int>>& times, int n, int k) {
        // graph[u] lists {v, w}: a message at u reaches v w milliseconds later. Servers are
        // numbered 1..n, so slot 0 is unused.
        vector<vector<pair<int, int>>> graph(n + 1);
        for (const vector<int>& t : times) graph[t[0]].push_back({t[1], t[2]});

        // Dijkstra with a min-heap of {time, server}. A server is final when it is popped.
        const int INF = INT_MAX;
        vector<int> dist(n + 1, INF);
        dist[k] = 0;
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> heap;
        heap.push({0, k});
        while (!heap.empty()) {
            auto [time, server] = heap.top();
            heap.pop();
            if (time > dist[server]) continue;  // stale: a faster time was handled already
            for (auto [next, w] : graph[server]) {
                int arrival = time + w;  // at most 10^4 * 10^4: fits an int
                if (arrival < dist[next]) {
                    dist[next] = arrival;
                    heap.push({arrival, next});  // the old entry for next goes stale
                }
            }
        }

        // Everyone has the message when the last server gets it.
        int latest = 0;
        for (int v = 1; v <= n; v++) {
            if (dist[v] == INF) return -1;
            latest = max(latest, dist[v]);
        }
        return latest;
    }
};
