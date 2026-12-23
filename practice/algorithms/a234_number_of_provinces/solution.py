class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        # The matrix is an undirected graph: city i and city j share an edge when
        # isConnected[i][j] is 1. A province is a connected component, so count the components.
        n = len(isConnected)
        visited = [False] * n  # shared by every search: a city is claimed once, for good
        provinces = 0

        for start in range(n):
            if visited[start]:
                continue  # an earlier search reached it: its province is already counted

            # No earlier search reached this city, so it is in a province we haven't seen.
            # Count it, then mark the whole province so none of its cities starts another one.
            provinces += 1
            visited[start] = True
            stack = [start]
            while stack:
                city = stack.pop()
                # A city's neighbours are the 1s in its row (the diagonal 1 is the city itself,
                # which is already marked).
                for other, road in enumerate(isConnected[city]):
                    if road and not visited[other]:
                        visited[other] = True  # mark on push, so no city is pushed twice
                        stack.append(other)

        return provinces
