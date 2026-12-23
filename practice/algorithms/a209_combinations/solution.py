class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        out: list[list[int]] = []
        path: list[int] = []  # the combination being built, in increasing order

        def backtrack(start: int) -> None:
            """Complete path in every way, choosing numbers from `start` to n."""
            if len(path) == k:
                out.append(path[:])  # k numbers: record a copy, and go no deeper
                return
            need = k - len(path)
            # The next number is followed by need - 1 bigger ones, all at most n, so it can be
            # at most n - need + 1. A bigger one leaves too few numbers to finish, so the loop
            # stops there: every call made is on the way to at least one combination.
            for x in range(start, n - need + 2):
                path.append(x)  # choose
                backtrack(x + 1)  # explore: only bigger numbers, so each set is built once
                path.pop()  # un-choose

        backtrack(1)
        return out
