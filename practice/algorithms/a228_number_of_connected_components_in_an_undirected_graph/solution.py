class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        # An adjacency list with one entry per node, so nodes without edges are included.
        neighbors: list[list[int]] = [[] for _ in range(n)]
        for a, b in edges:
            neighbors[a].append(b)  # undirected: each edge goes in both lists
            neighbors[b].append(a)

        # One seen list shared by every search, so each node is explored once in total.
        seen = [False] * n
        components = 0
        for start in range(n):
            if seen[start]:
                continue  # an earlier search already reached it: its component is counted
            # No earlier search reached start, so it is in a new component. Search from it to
            # mark the whole component, so none of its other nodes starts a search of its own.
            components += 1
            seen[start] = True
            stack = [start]  # an explicit stack: no recursion limit to worry about
            while stack:
                node = stack.pop()
                for nxt in neighbors[node]:
                    if not seen[nxt]:
                        seen[nxt] = True  # mark when pushed, so no node is pushed twice
                        stack.append(nxt)
        return components
