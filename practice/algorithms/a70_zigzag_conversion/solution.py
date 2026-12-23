class Solution:
    def convert(self, s: str, numRows: int) -> str:
        # One row: there is no zigzag, and the row index below could never turn around (row 0
        # would be both the top and the bottom). At least as many rows as characters: they all
        # sit in the first column, top to bottom. Either way, reading by rows gives s back.
        if numRows == 1 or numRows >= len(s):
            return s

        # Columns never matter, only rows: one list per row, filled in the order of s.
        rows: list[list[str]] = [[] for _ in range(numRows)]
        row, step = 0, 1  # start at the top, moving down
        for ch in s:
            rows[row].append(ch)
            # Turn around after placing a character on the top or the bottom row.
            if row == 0:
                step = 1
            elif row == numRows - 1:
                step = -1
            row += step

        # Read the rows top to bottom.
        return "".join("".join(r) for r in rows)
