class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        out: list[list[int]] = []
        path: list[int] = []  # the permutation being built: one list, shared by every call
        used = [False] * n  # used[i]: nums[i] is already in path

        def backtrack() -> None:
            """Fill the remaining places of path in every way, with the unused elements."""
            if len(path) == n:
                out.append(path[:])  # every element placed: record a copy, path keeps changing
                return
            # All of nums, not a start index onwards: an element left of the last one chosen
            # may still come next, as long as it isn't in the path yet.
            for i in range(n):
                if used[i]:
                    continue
                used[i] = True  # choose
                path.append(nums[i])
                backtrack()  # explore
                path.pop()  # un-choose, both halves: the element leaves the path
                used[i] = False  # and is free again for the next branch

        backtrack()
        return out
