class Solution:
    def solve(self, board: list[list[str]]) -> None:
        rows, cols = len(board), len(board[0])

        # Turn the question round: instead of asking whether each region is surrounded, find
        # every "O" that can reach the border. Those are exactly the ones that survive.
        # Start from every "O" on the border at once and mark what they reach as safe ("S").
        stack = []
        for r in range(rows):
            for c in range(cols):
                on_border = r in (0, rows - 1) or c in (0, cols - 1)
                if on_border and board[r][c] == "O":
                    board[r][c] = "S"  # mark when pushed, so no cell is pushed twice
                    stack.append((r, c))

        # One search from all the border cells together. An explicit stack, not recursion: a
        # region can wind through the whole board, and recursion that deep runs out of stack.
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                    board[nr][nc] = "S"
                    stack.append((nr, nc))

        # Every "O" still unmarked has no path to the border: capture it. Then restore the safe
        # cells to "O".
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"
