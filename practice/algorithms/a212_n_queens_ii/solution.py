class Solution:
    def totalNQueens(self, n: int) -> int:
        full = (1 << n) - 1  # one bit per column: bit c stands for column c

        def count(cols: int, down: int, up: int) -> int:
            """The number of ways to fill the remaining rows. Each mask marks the columns of the
            current row that the queens above attack: along a column (cols), along a diagonal
            going down to the right (down) or going down to the left (up)."""
            if cols == full:
                return 1  # every column has its queen, so every row does: one placement
            total = 0
            free = ~(cols | down | up) & full  # the safe squares; & full drops the bits past n
            while free:
                bit = free & -free  # the lowest safe column
                free ^= bit  # cross it off
                # Put a queen there and move to the next row. Its column stays taken. Each
                # down-right diagonal reaches one column further right in the next row, so that
                # mask shifts up by one bit; each down-left diagonal shifts down. Bits shifted
                # past the edge are diagonals that have left the board.
                total += count(cols | bit, ((down | bit) << 1) & full, (up | bit) >> 1)
            return total

        # The masks are arguments, so every call has its own copies: nothing to undo.
        return count(0, 0, 0)
