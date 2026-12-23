class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        out: list[list[int]] = []
        path: list[int] = []  # the digits chosen so far, in increasing order

        def backtrack(start: int, remaining: int) -> None:
            """Complete path with digits from `start` to 9 so that they add up to `remaining`."""
            if len(path) == k:
                # k digits: an answer only if they hit the sum exactly. Either way, a longer
                # path can't be an answer, so go no deeper.
                if remaining == 0:
                    out.append(path[:])  # record a copy, since path keeps changing
                return
            for x in range(start, 10):
                if x > remaining:
                    break  # it would overshoot, and so would every later (bigger) digit
                path.append(x)  # choose
                # x + 1: each digit at most once, and sets built in increasing order only, so
                # [1, 9] is found and [9, 1] is not.
                backtrack(x + 1, remaining - x)  # explore
                path.pop()  # un-choose

        backtrack(1, n)
        return out
