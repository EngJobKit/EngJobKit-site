class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # paths(r, c) = the number of routes from the top-left cell to cell (r, c). The last move
        # into (r, c) came either from above or from the left, and no route does both, so
        #     paths(r, c) = paths(r - 1, c) + paths(r, c - 1)
        # Every cell of the top row and of the left column has exactly one route: a straight line.
        #
        # Filled row by row, each row needs only the row above it, so one list is enough. When
        # row[c] is about to be updated it still holds the value from the row above, and
        # row[c - 1] already holds the new value to the left. O(m * n) time, O(n) space.
        row = [1] * n  # the top row: one route to every cell
        for _ in range(1, m):
            for c in range(1, n):  # row[0] stays 1: the left column
                row[c] += row[c - 1]  # from above (old row[c]) + from the left (new row[c - 1])
        return row[n - 1]  # the bottom-right cell
