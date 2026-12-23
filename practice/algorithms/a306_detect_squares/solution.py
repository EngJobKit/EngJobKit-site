from collections import Counter, defaultdict


class DetectSquares:
    def __init__(self) -> None:
        # How many copies of each point have been added. Duplicates count separately, so a
        # corner with two copies makes twice as many squares.
        self.copies: Counter[tuple[int, int]] = Counter()
        # x -> the y values of the points in that column, with their copies: the candidates
        # for the corner directly above or below a query point.
        self.columns: defaultdict[int, Counter[int]] = defaultdict(Counter)

    def add(self, point: list[int]) -> None:
        x, y = point
        self.copies[x, y] += 1
        self.columns[x][y] += 1

    def count(self, point: list[int]) -> int:
        x, y = point
        total = 0
        # Every axis-aligned square with a corner at (x, y) has a second corner in the same
        # column, (x, py). That fixes the side, d = py - y, and leaves two squares: one to the
        # right, with corners (x + d, y) and (x + d, py), and its mirror image to the left.
        for py, above in self.columns.get(x, {}).items():
            d = py - y
            if d == 0:
                continue  # the query's own spot: a square needs a positive side
            for px in (x + d, x - d):
                # Each choice of one copy per corner is a different square, so multiply.
                # A Counter returns 0 for a missing point without storing it.
                total += above * self.copies[px, y] * self.copies[px, py]
        return total
