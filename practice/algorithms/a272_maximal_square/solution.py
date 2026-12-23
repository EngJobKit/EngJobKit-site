class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        # side(r, c) = the side of the largest all-"1" square whose BOTTOM-RIGHT corner is (r, c).
        # For a "1" cell it is 1 + the smallest of the three neighbors' values: above, left and
        # up-left. Each of those squares covers part of the new one, and the smallest of them is
        # what stops it from growing. A "0" cell ends no square: 0.
        #
        # Row r reads only row r - 1, so one array is enough. side[c + 1] is column c's value
        # (side[0] is a column of zeros left of the grid, so column 0 needs no bounds check).
        # While we work on row r:
        #   side[c + 1] before it is overwritten = the value above (row r - 1)
        #   side[c], already overwritten          = the value to the left (row r)
        #   up_left                               = the old side[c], saved before it changed
        cols = len(matrix[0])
        side = [0] * (cols + 1)
        best = 0

        for row in matrix:
            up_left = 0  # left of column 0 is outside the grid
            for c in range(cols):
                above = side[c + 1]
                if row[c] == "1":
                    side[c + 1] = 1 + min(above, side[c], up_left)
                    best = max(best, side[c + 1])
                else:
                    side[c + 1] = 0
                up_left = above  # for column c + 1, this cell's old value is up-left

        return best * best  # the area, not the side
