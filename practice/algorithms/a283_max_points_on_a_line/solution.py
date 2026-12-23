from math import gcd


class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n  # one point, or two: any two points lie on a line
        best = 0
        for i in range(n):
            x1, y1 = points[i]
            # Every line through points[i] is fixed by its direction, so group the points after
            # it by direction. Two points with the same direction from points[i] are on the same
            # line through it. Looking only at later points is enough: each line is counted in
            # full when its first point (in list order) is the anchor.
            directions: dict[tuple[int, int], int] = {}
            for j in range(i + 1, n):
                dx = points[j][0] - x1
                dy = points[j][1] - y1
                # The key must be exact, so no float slope dy / dx (it divides by zero on a
                # vertical line). Reduce the step (dx, dy) by its gcd instead: (2, 1), (6, 3) and
                # (-4, -2) all become a multiple of the same smallest step. g is never 0,
                # because the points are distinct, and math.gcd is never negative.
                g = gcd(dx, dy)
                dx, dy = dx // g, dy // g
                # (2, 1) and (-2, -1) point opposite ways along the same line: make dx positive
                # (or, on a vertical line, dy positive) so they share a key.
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                directions[dx, dy] = directions.get((dx, dy), 0) + 1
            # The biggest group, plus points[i] itself, is the best line through points[i].
            best = max(best, max(directions.values(), default=0) + 1)
        return best
