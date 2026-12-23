class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        out = []
        # The cells not yet visited always form a rectangle: rows top..bottom and columns
        # left..right, inclusive. Each side walked is removed by moving its boundary inwards.
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        while top <= bottom and left <= right:
            for c in range(left, right + 1):  # top row, left to right
                out.append(matrix[top][c])
            top += 1
            for r in range(top, bottom + 1):  # right column, top to bottom
                out.append(matrix[r][right])
            right -= 1
            # The rectangle may now be empty: if the ring was a single row, its "bottom row" is
            # the row just walked, and if it was a single column, its "left column" is the
            # column just walked. Check before walking back along them.
            if top <= bottom:
                for c in range(right, left - 1, -1):  # bottom row, right to left
                    out.append(matrix[bottom][c])
                bottom -= 1
            if left <= right:
                for r in range(bottom, top - 1, -1):  # left column, bottom to top
                    out.append(matrix[r][left])
                left += 1
        return out
