class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        digits = set("123456789")
        # The digits already used in each row, each column and each 3 x 3 box, so that checking
        # a digit is three set lookups instead of a scan. Boxes are numbered 0 to 8, left to
        # right and top to bottom: cell (r, c) is in box (r // 3) * 3 + c // 3.
        rows: list[set[str]] = [set() for _ in range(9)]
        cols: list[set[str]] = [set() for _ in range(9)]
        boxes: list[set[str]] = [set() for _ in range(9)]
        empty: list[tuple[int, int, int]] = []  # the cells still to fill, as (row, col, box)
        for r in range(9):
            for c in range(9):
                d, b = board[r][c], (r // 3) * 3 + c // 3
                if d == ".":
                    empty.append((r, c, b))
                else:
                    rows[r].add(d)
                    cols[c].add(d)
                    boxes[b].add(d)

        def solve() -> bool:
            """Fill every cell in `empty` and return True, or return False, with the board and
            the sets as they were, if the digits placed so far can't lead to a solution."""
            if not empty:
                return True  # every cell is filled, and every digit was checked as it went in
            # Fill the most constrained cell next: the one with the fewest digits left. A cell
            # with one option is forced, and a cell with none shows at once that an earlier
            # guess was wrong, before any more work is built on it.
            best, options = 0, None
            for i, (r, c, b) in enumerate(empty):
                left = digits - rows[r] - cols[c] - boxes[b]
                if options is None or len(left) < len(options):
                    best, options = i, left
                    if len(left) <= 1:
                        break  # nothing can beat this cell
            cell = empty[best]
            empty[best] = empty[-1]  # take the cell out in O(1): the order of `empty` is free
            empty.pop()
            r, c, b = cell
            for d in sorted(options):
                # Choose: write the digit and mark it used in the cell's row, column and box.
                board[r][c] = d
                rows[r].add(d)
                cols[c].add(d)
                boxes[b].add(d)
                if solve():
                    return True  # stop here: going on would undo the solution on the way back
                # Un-choose: this digit led to a dead end, so take it back and try the next.
                rows[r].remove(d)
                cols[c].remove(d)
                boxes[b].remove(d)
            board[r][c] = "."  # no digit works: an earlier choice was wrong
            empty.append(cell)
            return False

        solve()
