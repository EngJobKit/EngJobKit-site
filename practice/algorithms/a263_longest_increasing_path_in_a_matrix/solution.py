class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])

        # longest[r][c] = the length of the longest increasing path that STARTS at (r, c).
        # Such a path steps to a strictly larger neighbour and continues from there, so
        #     longest(cell) = 1 + max(longest(nb) for each neighbour nb with a larger value)
        # (just 1 if no neighbour is larger). Steps only go uphill, so a path can never come
        # back to a cell: the "graph" of steps has no cycles, and this recursion is well defined.
        longest = [[1] * cols for _ in range(rows)]

        # Bottom-up: every cell depends only on LARGER neighbours, so handle the cells from the
        # largest value down. By the time a cell is reached, each larger neighbour is final.
        # Sorting by value is a topological order of the uphill steps, and it needs no
        # recursion, so the call stack can't overflow even when the path snakes through all
        # 40,000 cells.
        cells = sorted(
            ((matrix[r][c], r, c) for r in range(rows) for c in range(cols)), reverse=True
        )
        for value, r, c in cells:
            best = 1
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > value:
                    best = max(best, 1 + longest[nr][nc])  # step uphill to the neighbour
            longest[r][c] = best

        # The best path starts somewhere: take the largest value in the table.
        return max(max(row) for row in longest)
