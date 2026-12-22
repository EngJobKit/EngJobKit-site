class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def search(r: int, c: int, k: int) -> bool:
            """Can word[k:] be spelled by a walk from (r, c) that avoids the cells in use?"""
            # Check the letter first: a mismatch cuts off every walk that goes on from here.
            # A cell on the current walk holds "#", which no letter equals, so it fails too.
            if board[r][c] != word[k]:
                return False
            if k == len(word) - 1:
                return True  # that was the last letter
            board[r][c] = "#"  # choose: this cell is in use for the rest of the walk
            found = False
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and search(nr, nc, k + 1):
                    found = True
                    break  # one way is enough
            # Un-choose: another walk may need this cell. Doing it before returning, found or
            # not, also hands the caller's board back unchanged.
            board[r][c] = word[k]
            return found

        # Any cell can be the start. any() stops at the first one that works.
        return any(search(r, c, 0) for r in range(rows) for c in range(cols))
