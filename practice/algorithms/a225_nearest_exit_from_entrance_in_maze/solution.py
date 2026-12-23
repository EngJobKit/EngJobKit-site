class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        rows, cols = len(maze), len(maze[0])
        er, ec = entrance

        # Breadth-first search from the entrance, one level at a time: `level` holds every cell
        # exactly `steps` moves away. The first exit found is on the lowest level, so it is
        # the nearest one.
        seen = [[False] * cols for _ in range(rows)]
        seen[er][ec] = True  # the entrance is never "discovered", so it can't count as an exit
        level = [(er, ec)]
        steps = 0
        while level:
            steps += 1  # every cell discovered from this level is `steps` moves away
            next_level = []
            for r, c in level:
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue  # stepping off the grid is not a move: exits are cells
                    if maze[nr][nc] == "+" or seen[nr][nc]:
                        continue
                    if nr in (0, rows - 1) or nc in (0, cols - 1):
                        return steps  # an empty border cell: the nearest exit
                    seen[nr][nc] = True  # mark when discovered, so nothing is queued twice
                    next_level.append((nr, nc))
            level = next_level
        # The search ran out of cells without meeting the border.
        return -1
