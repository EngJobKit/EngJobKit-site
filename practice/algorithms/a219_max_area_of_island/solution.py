class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        # seen[r][c]: some island's search has already counted this cell. A separate grid
        # leaves the caller's map untouched; overwriting land with 0 would work too.
        seen = [[False] * cols for _ in range(rows)]
        best = 0  # no land at all leaves the answer at 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != 1 or seen[r][c]:
                    continue  # water, or part of an island already measured

                # The first cell of a new island: search it, counting cells as they are popped.
                # An explicit stack, not recursion: an island can cover the whole grid, and a
                # recursive search that deep can run out of call stack.
                seen[r][c] = True
                stack = [(r, c)]
                area = 0
                while stack:
                    cr, cc = stack.pop()
                    area += 1
                    for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                        if (
                            0 <= nr < rows
                            and 0 <= nc < cols
                            and grid[nr][nc] == 1
                            and not seen[nr][nc]
                        ):
                            seen[nr][nc] = True  # mark when pushed: no cell is pushed twice
                            stack.append((nr, nc))

                best = max(best, area)  # the island is complete: compare it once
        return best
