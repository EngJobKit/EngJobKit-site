class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        # The digits seen so far in each row, each column and each 3 x 3 box: 27 sets in all.
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        for r in range(9):
            for c in range(9):
                digit = board[r][c]
                if digit == ".":
                    continue  # an empty cell can't clash with anything
                # Boxes are numbered 0 to 8, left to right, top to bottom. r // 3 is the band of
                # boxes the row is in (0, 1 or 2) and c // 3 the box within that band.
                box = (r // 3) * 3 + c // 3
                if digit in rows[r] or digit in cols[c] or digit in boxes[box]:
                    return False  # the digit is already in one of the three groups it belongs to
                rows[r].add(digit)
                cols[c].add(digit)
                boxes[box].add(digit)
        return True  # every filled cell was the first of its digit in all three groups
