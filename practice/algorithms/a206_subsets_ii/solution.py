class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        # Sorted, so that copies of a value sit side by side and a repeat can be spotted by
        # comparing an element with the one before it.
        nums = sorted(nums)
        out: list[list[int]] = []
        path: list[int] = []  # the subset being built: one list, shared by every call

        def backtrack(start: int) -> None:
            """Record the current subset, then extend it with each element from `start` on."""
            out.append(path[:])  # every node is a distinct subset: record a copy
            for i in range(start, len(nums)):
                # Each pass of this loop fills the same place of the subset. A value equal to
                # the previous option was tried in this place already, with more elements left
                # after it, so this branch would only find subsets found there.
                # i > start, not i > 0: the first option may repeat the value chosen just
                # before, and taking it is how [5, 5] is built.
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])  # choose
                backtrack(i + 1)  # explore: only elements to the right
                path.pop()  # un-choose

        backtrack(0)
        return out
