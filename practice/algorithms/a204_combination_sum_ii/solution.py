class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        # Sorted, for two reasons: copies of a value sit side by side, so a repeat is spotted by
        # comparing with the element before it, and the loop can stop at the first candidate
        # that is too big.
        candidates = sorted(candidates)
        out: list[list[int]] = []
        path: list[int] = []  # the combination being built: one list, shared by every call

        def backtrack(start: int, remaining: int) -> None:
            """Fill `remaining` in every way, using each element from index `start` on once."""
            if remaining == 0:
                out.append(path[:])  # exactly full: record a copy, since path keeps changing
                return
            for i in range(start, len(candidates)):
                c = candidates[i]
                # Each pass of this loop puts a value in the same place of the combination. If
                # c equals the previous option, that value has already been tried in this place
                # (with even more elements left after it), so this branch would only repeat it.
                # i > start, not i > 0: the first option here may equal the value chosen just
                # before, and taking it is how [1, 1, 4] is built.
                if i > start and c == candidates[i - 1]:
                    continue
                if c > remaining:
                    break  # it would overshoot, and so would every later (bigger) candidate
                path.append(c)  # choose
                backtrack(i + 1, remaining - c)  # explore: i + 1, so each element is used once
                path.pop()  # un-choose

        backtrack(0, target)
        return out
