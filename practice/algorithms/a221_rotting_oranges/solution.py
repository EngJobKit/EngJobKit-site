class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        # One pass to find the starting state: every rotten orange is a source, and we count
        # the fresh ones so we know when (and whether) the rot has reached them all.
        fresh = 0
        wave = []  # the oranges that turned rotten most recently: at the start, all rotten ones
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    wave.append((r, c))

        # Multi-source breadth-first search, one wave per minute. Every rotten orange spreads at
        # the same time, so all of them start in the first wave together.
        minutes = 0
        while wave and fresh:
            next_wave = []
            for r, c in wave:
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        # Rot it now, so a second rotten neighbour in this wave skips it. This
                        # changes the caller's grid; copy it first if that matters.
                        grid[nr][nc] = 2
                        fresh -= 1
                        next_wave.append((nr, nc))
            wave = next_wave
            minutes += 1  # this minute's wave has spread

        # If the waves ran out with fresh oranges left, nothing can ever reach them.
        return minutes if fresh == 0 else -1
