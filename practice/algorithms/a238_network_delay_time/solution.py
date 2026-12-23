import heapq


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        # graph[u] lists (v, w): a message at u reaches v w milliseconds later. Servers are
        # numbered 1..n, so slot 0 is unused.
        graph: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
        for u, v, w in times:
            graph[u].append((v, w))

        # Dijkstra: dist[v] is the earliest time found so far for v. The heap holds
        # (time, server) pairs; the smallest time comes out first.
        inf = float("inf")
        dist = [inf] * (n + 1)
        dist[k] = 0
        heap = [(0, k)]
        while heap:
            time, server = heapq.heappop(heap)
            if time > dist[server]:
                continue  # stale: a faster time for this server was pushed and handled already
            # `time` is final for `server`: nothing unsettled can reach it any sooner, because
            # link times are never negative. Use its links to improve its neighbours.
            for nxt, w in graph[server]:
                arrival = time + w
                if arrival < dist[nxt]:
                    dist[nxt] = arrival
                    heapq.heappush(heap, (arrival, nxt))  # the old entry for nxt goes stale

        # Everyone has the message when the last server gets it.
        latest = max(dist[1:])
        return -1 if latest == inf else latest
