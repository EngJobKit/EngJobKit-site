class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        # Every pair of points can be joined, so the graph is complete: about n^2 / 2 edges.
        # Prim's algorithm grows one tree, always adding the cheapest link out of it. With a
        # plain array of costs instead of a heap, each step is O(n), and O(n^2) in all, which is
        # the best possible when every pair is an edge.

        # Start the tree at point 0. For each point still outside, keep the cost of its cheapest
        # link to any point in the tree (for now, the tree is only point 0).
        tx, ty = points[0]
        outside = points[1:]
        cost = [abs(x - tx) + abs(y - ty) for x, y in outside]

        total = 0
        while outside:
            # The cheapest link out of the tree is always part of some minimum spanning tree.
            i = min(range(len(cost)), key=cost.__getitem__)
            total += cost[i]
            tx, ty = outside[i]

            # Remove point i in O(1): move the last outside point into its slot.
            outside[i], cost[i] = outside[-1], cost[-1]
            outside.pop()
            cost.pop()

            # Only the newcomer can offer the remaining points a cheaper link.
            for j, (x, y) in enumerate(outside):
                d = abs(x - tx) + abs(y - ty)
                if d < cost[j]:
                    cost[j] = d

        return total
