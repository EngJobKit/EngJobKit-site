class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        # The last move into a cell comes from above or from the left, and those two sets of
        # paths are different, so
        #     paths(r, c) = paths(r - 1, c) + paths(r, c - 1),   and 0 on an obstacle.
        # Filling rows top to bottom, each left to right, has both of those ready.
        #
        # Row r reads only row r - 1, so one array is enough. While we work on row r:
        #   ways[c] before it is updated = the paths to (r - 1, c), the cell above
        #   ways[c - 1], already updated  = the paths to (r, c - 1), the cell to the left
        n = len(obstacleGrid[0])
        ways = [0] * n
        # One way to "arrive" at the start from a virtual row above the grid. Every other cell of
        # that row is 0, so row 0 can only be reached from the left, as it should. If the start
        # is an obstacle, it is zeroed straight away and every count stays 0.
        ways[0] = 1

        for row in obstacleGrid:
            for c in range(n):
                if row[c] == 1:
                    ways[c] = 0  # no path enters an obstacle, so none leaves it either
                elif c > 0:
                    ways[c] += ways[c - 1]  # from above (the old value) plus from the left
                # c == 0 and open: only from above, so ways[0] keeps its value

        return ways[-1]
