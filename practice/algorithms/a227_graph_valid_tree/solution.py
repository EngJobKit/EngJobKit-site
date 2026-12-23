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
            return False  # already connected: this edge would close a loop
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra  # the smaller tree goes under the larger, so paths stay short
        self.size[ra] += self.size[rb]
        return True


class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        # A tree on n nodes has exactly n - 1 edges. Fewer can't connect everything, and more
        # must close a loop. This also rules out most bad inputs in O(1).
        if len(edges) != n - 1:
            return False

        # With exactly n - 1 edges, "no loop" is enough: each edge that doesn't close a loop
        # joins two groups, so n - 1 of them merge the n single nodes into one group.
        # union returns False when a and b are already connected, so that edge closes a loop;
        # all() stops at the first such edge.
        groups = UnionFind(n)
        return all(groups.union(a, b) for a, b in edges)
