class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        islands = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "1":
                    continue  # water, or land that an earlier island's search already sank

                # Land that no earlier search reached: the first cell of a new island.
                islands += 1

                # Flood the whole island and sink it ("1" -> "0"), so the scan never counts
                # any of its cells again. Overwriting the grid doubles as the seen set; it does
                # change the caller's grid, so say so, or keep a separate set of seen cells.
                # An explicit stack, not recursion: one island can fill the whole grid, and a
                # recursive search that deep runs out of call stack.
                grid[r][c] = "0"
                stack = [(r, c)]
                while stack:
                    cr, cc = stack.pop()
                    for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                            # Sink a cell when it is pushed, not when it is popped, so that two
                            # neighbours can't both push it.
                            grid[nr][nc] = "0"
                            stack.append((nr, nc))
        return islands
