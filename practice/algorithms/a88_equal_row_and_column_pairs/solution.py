from collections import Counter


class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        # How many times each distinct row occurs. The key is the whole row as a tuple: lists
        # can't be dictionary keys, tuples can, and two tuples are equal exactly when they hold
        # the same values in the same order.
        row_counts = Counter(tuple(row) for row in grid)
        # zip(*grid) yields the columns, each read top to bottom as a tuple, the same shape as
        # the row keys. A column forms a pair with every row equal to it, so it adds that row's
        # count (0 when no row matches).
        return sum(row_counts[col] for col in zip(*grid, strict=True))
