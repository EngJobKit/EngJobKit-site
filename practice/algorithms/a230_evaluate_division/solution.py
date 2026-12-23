from collections import deque


class Solution:
    def calcEquation(
        self, equations: list[list[str]], values: list[float], queries: list[list[str]]
    ) -> list[float]:
        # A weighted graph: graph[a][b] is the value of a / b. Each fact gives an edge both ways,
        # since a / b = v also says b / a = 1 / v.
        graph: dict[str, dict[str, float]] = {}
        for (a, b), value in zip(equations, values, strict=True):
            graph.setdefault(a, {})[b] = value
            graph.setdefault(b, {})[a] = 1 / value

        return [self.ratio(graph, start, goal) for start, goal in queries]

    def ratio(self, graph: dict[str, dict[str, float]], start: str, goal: str) -> float:
        """start / goal, or -1.0 if the facts don't determine it."""
        if start not in graph or goal not in graph:
            return -1.0  # a variable no equation mentions: nothing is known, not even x / x

        # BFS from start, carrying for every variable x reached the value of start / x.
        # Moving along an edge x -> y multiplies by x / y: start / y = (start / x) * (x / y).
        # The facts never contradict each other, so every path gives the same product, and
        # each variable needs visiting only once.
        found = {start: 1.0}
        queue = deque([start])
        while queue:
            x = queue.popleft()
            if x == goal:
                return found[x]
            for y, x_over_y in graph[x].items():
                if y not in found:
                    found[y] = found[x] * x_over_y
                    queue.append(y)
        return -1.0  # goal is in a different group: no chain of facts links the two
