from collections import deque

EMPTY = 2147483647  # an empty room no gate has reached (yet)


class Solution:
    def wallsAndGates(self, rooms: list[list[int]]) -> None:
        rows, cols = len(rooms), len(rooms[0])

        # Multi-source breadth-first search: every gate goes into the queue at the start, at
        # distance 0. The queue then hands out rooms in order of distance from their nearest
        # gate: all the rooms 1 step from some gate, then all those 2 steps away, and so on.
        queue = deque((r, c) for r in range(rows) for c in range(cols) if rooms[r][c] == 0)

        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                # Only an empty room no search has reached. Walls (-1) and gates (0) never
                # change, and a room that already has a distance got it from a gate at least
                # as close, because rooms leave the queue in order of distance.
                if 0 <= nr < rows and 0 <= nc < cols and rooms[nr][nc] == EMPTY:
                    rooms[nr][nc] = rooms[r][c] + 1  # the grid itself stores the distances
                    queue.append((nr, nc))
        # Rooms that no gate can reach are still EMPTY, as required. Nothing is returned: the
        # caller's grid has been filled in place.
