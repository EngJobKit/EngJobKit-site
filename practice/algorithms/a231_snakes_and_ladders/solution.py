from collections import deque


class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        last = n * n

        # Undo the zigzag: jump[s] is where square s sends you (-1 for an ordinary square).
        # The bottom row of the board holds squares 1 to n, left to right; each row above runs
        # the other way. Index 0 is a placeholder, so jump[s] lines up with square s.
        jump = [-1]
        for i, row in enumerate(reversed(board)):
            jump += row if i % 2 == 0 else row[::-1]

        # BFS from square 1: moves[s] is the fewest moves that leave you resting on square s,
        # or -1 if no move sequence found so far does. BFS takes squares in order of their move
        # count, so the first time a square is reached is the fewest moves to it.
        moves = [-1] * (last + 1)
        moves[1] = 0
        queue = deque([1])
        while queue:
            square = queue.popleft()
            for roll in range(1, 7):
                landing = square + roll
                if landing > last:
                    break  # you can't move past the last square
                # Follow a ladder or snake if there is one, but only one: don't look up where
                # it leads.
                rest = jump[landing] if jump[landing] != -1 else landing
                if moves[rest] == -1:  # the first time this square is reached
                    moves[rest] = moves[square] + 1
                    if rest == last:
                        return moves[rest]
                    queue.append(rest)
        return -1  # every reachable square explored without reaching the last one
