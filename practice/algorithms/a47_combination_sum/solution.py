class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        # Sorted, so that the loop below can stop at the first candidate that is too big.
        candidates = sorted(candidates)
        out: list[list[int]] = []
        path: list[int] = []  # the combination being built: one list, shared by every call

        def backtrack(start: int, remaining: int) -> None:
            """Fill `remaining` in every way, using only candidates from index `start` on."""
            if remaining == 0:
                out.append(path[:])  # exactly full: record a copy, since path keeps changing
                return
            for i in range(start, len(candidates)):
                c = candidates[i]
                if c > remaining:
                    break  # it would overshoot, and so would every later (bigger) candidate
                path.append(c)  # choose
                # i, not i + 1: c may be used again. Never less than i: going back to a smaller
                # candidate would build the same combination in a second order.
                backtrack(i, remaining - c)  # explore
                path.pop()  # un-choose

        backtrack(0, target)
        return out
