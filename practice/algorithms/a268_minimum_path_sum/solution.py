import math


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        # The last step into a cell comes from above or from the left, so
        #     cheapest(r, c) = grid[r][c] + min(cheapest(r - 1, c), cheapest(r, c - 1)).
        # Filling rows top to bottom, each left to right, has both of those ready.
        #
        # Row r reads only row r - 1, so one array is enough. While we work on row r:
        #   cost[c] before it is overwritten = the cheapest cost to reach (r - 1, c), from above
        #   cost[c - 1], already overwritten = the cheapest cost to reach (r, c - 1), from the left
        #
        # A virtual row above the grid starts it off: 0 above the start, so cell (0, 0) costs
        # just grid[0][0], and infinity elsewhere, so the rest of row 0 can only come from
        # the left.
        cost = [0] + [math.inf] * (len(grid[0]) - 1)
        for row in grid:
            cost[0] += row[0]  # the first column can only be reached from above
            for c in range(1, len(row)):
                cost[c] = min(cost[c], cost[c - 1]) + row[c]
        return cost[-1]
