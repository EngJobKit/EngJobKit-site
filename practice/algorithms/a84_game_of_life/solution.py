class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        # Each cell stores two generations at once: bit 0 is its state now, bit 1 its state in
        # the next generation. The first pass only ever sets bit 1, so bit 0 stays untouched
        # and every neighbour count still reads the current generation.
        rows, cols = len(board), len(board[0])
        for r in range(rows):
            for c in range(cols):
                # Count the live cells in the 3 x 3 block around (r, c), clipped to the board.
                live = 0
                for nr in range(max(r - 1, 0), min(r + 2, rows)):
                    for nc in range(max(c - 1, 0), min(c + 2, cols)):
                        live += board[nr][nc] & 1  # bit 0 only: the current state
                alive = board[r][c] & 1
                live -= alive  # the block included the cell itself
                # Alive next time: a birth (exactly 3) or a survivor (alive now with 2 or 3).
                if live == 3 or (alive and live == 2):
                    board[r][c] |= 2  # set bit 1; everything else stays dead (bit 1 = 0)
        # Second pass: shift the next generation down into bit 0.
        for r in range(rows):
            for c in range(cols):
                board[r][c] >>= 1
