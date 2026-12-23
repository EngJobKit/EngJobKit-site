from collections import deque


class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        # Ignoring directions the roads form a tree. Hang it from town 0: every road joins a
        # town to its parent, and it must end up pointing towards the parent. So the answer is
        # the number of roads that point away from town 0.
        #
        # Store every road in both towns' lists, with a cost for crossing it in that direction:
        # road a -> b gives a the entry (b, 1) and b the entry (a, 0). When the search below
        # steps from a reached town x to a new town y, x is y's parent, so the cost is 1 exactly
        # when the road runs x -> y, away from town 0.
        neighbours: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for a, b in connections:
            neighbours[a].append((b, 1))  # stepping a -> b follows the road: it points away
            neighbours[b].append((a, 0))  # stepping b -> a goes against it: it points back

        # Breadth-first search from town 0, crossing roads in either direction.
        seen = [False] * n
        seen[0] = True
        queue = deque([0])
        reversed_roads = 0
        while queue:
            town = queue.popleft()
            for nxt, cost in neighbours[town]:
                if not seen[nxt]:  # nxt is a child of town: this is the road between them
                    seen[nxt] = True
                    reversed_roads += cost
                    queue.append(nxt)
        return reversed_roads
