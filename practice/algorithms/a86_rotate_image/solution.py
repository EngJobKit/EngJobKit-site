class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        # A quarter turn clockwise sends (r, c) to (c, n - 1 - r). That is two flips in a row,
        # each easy to do in place: over the main diagonal, (r, c) -> (c, r), then left to
        # right, (c, r) -> (c, n - 1 - r).
        n = len(matrix)
        # Flip 1, the transpose: swap each cell above the diagonal with its mirror below it.
        # Starting c at r + 1 visits each pair once; looping over every (r, c) would swap each
        # pair twice and put it back where it was.
        for r in range(n):
            for c in range(r + 1, n):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
        # Flip 2: mirror each row left to right. list.reverse works in place, in O(n).
        for row in matrix:
            row.reverse()
