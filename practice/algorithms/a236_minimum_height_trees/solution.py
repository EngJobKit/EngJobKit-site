class Solution:
    def findMinHeightTrees(self, n: int, edges: list[list[int]]) -> list[int]:
        # With one node, or two joined by an edge, every node is a best root.
        if n <= 2:
            return list(range(n))

        neighbours: list[list[int]] = [[] for _ in range(n)]
        degree = [0] * n
        for a, b in edges:
            neighbours[a].append(b)
            neighbours[b].append(a)
            degree[a] += 1
            degree[b] += 1

        # The farthest node from any node is a leaf, so removing all the leaves at once lowers
        # every remaining node's height by exactly one: the best roots stay the best. Peel the
        # tree one layer of leaves at a time until at most two nodes, the centre, remain.
        leaves = [v for v in range(n) if degree[v] == 1]
        remaining = n
        while remaining > 2:
            remaining -= len(leaves)
            next_leaves = []
            for leaf in leaves:
                degree[leaf] = 0  # peeled: it no longer counts as anyone's neighbour
                for nb in neighbours[leaf]:
                    if degree[nb] > 0:  # skip neighbours peeled in an earlier round
                        degree[nb] -= 1
                        if degree[nb] == 1:  # it just became a leaf of the next layer
                            next_leaves.append(nb)
            leaves = next_leaves

        # The last layer is the middle node or the two middle nodes of the longest path.
        return leaves
