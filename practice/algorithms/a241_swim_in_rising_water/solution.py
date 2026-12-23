import heapq


class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)
        # Dijkstra's algorithm where a route costs its highest square instead of the sum of its
        # steps. The heap holds (earliest time you can stand on this square, row, col), so the
        # square that floods first is always expanded first.
        seen = [[False] * n for _ in range(n)]
        seen[0][0] = True
        heap = [(grid[0][0], 0, 0)]  # you can't leave the start before it is under water

        while heap:
            time, r, c = heapq.heappop(heap)
            if r == n - 1 and c == n - 1:
                return time  # times come out in increasing order: this is the earliest

            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and not seen[nr][nc]:
                    # Entering a square costs only that square: wait until it floods, or go in
                    # now if it already has. Squares are popped in order of time, so this first
                    # push already has the best time, and marking on push is safe.
                    seen[nr][nc] = True
                    heapq.heappush(heap, (max(time, grid[nr][nc]), nr, nc))

        return -1  # never reached: in the end every square is under water
