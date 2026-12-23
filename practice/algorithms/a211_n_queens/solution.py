class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        boards: list[list[str]] = []
        queens: list[int] = []  # queens[r] = the column of the queen in row r

        # The lines that queens already occupy. Every square on a diagonal going down to the
        # right has the same row - col, and every square on one going down to the left has the
        # same row + col, so each diagonal is named by a number and a set lookup checks it.
        cols: set[int] = set()
        diagonals: set[int] = set()  # row - col
        anti_diagonals: set[int] = set()  # row + col

        def place(row: int) -> None:
            """Fill rows row..n-1 with queens, given the queens already in the rows above."""
            if row == n:
                # Every row has a queen and none attacks another: write the board out.
                boards.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
                return
            for col in range(n):
                if col in cols or row - col in diagonals or row + col in anti_diagonals:
                    continue  # attacked: skip this square, and every placement built on it
                # Choose: put a queen here and claim its column and both diagonals.
                queens.append(col)
                cols.add(col)
                diagonals.add(row - col)
                anti_diagonals.add(row + col)
                place(row + 1)  # explore: fill the rows below
                # Un-choose: lift the queen again so the next column can be tried.
                queens.pop()
                cols.remove(col)
                diagonals.remove(row - col)
                anti_diagonals.remove(row + col)

        # Each row holds exactly one queen, so the search goes row by row.
        place(0)
        return boards
