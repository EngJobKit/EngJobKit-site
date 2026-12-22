class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))  # every node starts as its own root, alone in its group
        self.size = [1] * n  # how many nodes are in the group (kept up to date for roots only)

    def find(self, x: int) -> int:
        # The root stands for the whole group: two nodes are connected if their roots are equal.
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving: skip a level as we climb
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False  # already connected: nothing to merge
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra  # the smaller tree goes under the larger, so paths stay short
        self.size[ra] += self.size[rb]
        return True


class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        # n edges on n connected nodes make exactly one loop. Add the edges in order: the first
        # one whose ends are already connected completes the loop, so it is the loop's last edge.
        groups = UnionFind(len(edges) + 1)  # nodes are 1..n: index 0 is never used
        for a, b in edges:
            if not groups.union(a, b):
                return [a, b]
        return []  # never reached: n edges can't join n nodes without making a loop
