class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        # Row 0 and column 0 become the notebooks: matrix[0][c] == 0 means "clear column c" and
        # matrix[r][0] == 0 means "clear row r". The two share the corner matrix[0][0], so let
        # the corner speak for row 0 only, and keep column 0's own answer in a flag.
        first_col_has_zero = any(matrix[r][0] == 0 for r in range(rows))

        # Pass 1: note every zero outside column 0 in the notebooks. Overwriting a notebook cell
        # with 0 loses nothing: its row or column is going to be cleared anyway.
        for r in range(rows):
            for c in range(1, cols):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0

        # Pass 2: clear the inner cells (outside row 0 and column 0) that the notebooks mark.
        # The notebooks themselves are cleared last, so they stay readable until then.
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0

        # Row 0 had a zero exactly when the corner is 0 now.
        if matrix[0][0] == 0:
            for c in range(cols):
                matrix[0][c] = 0
        # Column 0 had a zero exactly when the flag says so.
        if first_col_has_zero:
            for r in range(rows):
                matrix[r][0] = 0
