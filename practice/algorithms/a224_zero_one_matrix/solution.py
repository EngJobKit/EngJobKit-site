from collections import deque


class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        rows, cols = len(mat), len(mat[0])

        # dist[r][c]: the answer for each cell, or -1 while no search has reached it yet.
        # Every 0 is its own nearest 0, at distance 0, and they all start in the queue: a
        # multi-source breadth-first search from all the 0s at once.
        dist = [[-1] * cols for _ in range(rows)]
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    dist[r][c] = 0
                    queue.append((r, c))

        # The queue hands out cells in order of distance from the nearest 0, so the first time
        # the search reaches a cell, it has come the shortest way.
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1  # set when queued: final, and marks it seen
                    queue.append((nr, nc))
        return dist
