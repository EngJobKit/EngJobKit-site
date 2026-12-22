class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        out: list[list[int]] = []
        path: list[int] = []  # the subset being built: one list, shared by every call

        def backtrack(start: int) -> None:
            """Record the current subset, then extend it with each element from `start` on."""
            # Every partial choice is a subset, so there is nothing to wait for: record it now.
            # path[:] is a copy. Appending path itself would store the same list every time.
            out.append(path[:])
            for i in range(start, len(nums)):
                path.append(nums[i])  # choose
                # i + 1, so later choices only come from the right of nums[i]. That is what
                # makes [3, 8] possible and [8, 3] impossible: each subset is built one way.
                backtrack(i + 1)  # explore
                path.pop()  # un-choose: the next i starts from the same path
            # There's no base case to write: at start == len(nums) the loop has nothing to do.

        backtrack(0)
        return out
