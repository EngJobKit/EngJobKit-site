class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)
        # n numbers can fill at most the slots 1..n, so the answer is in 1..n + 1, and only the
        # values 1..n matter. Use the array itself as the hash set: move each value v in 1..n
        # to index v - 1 ("cyclic sort"). Everything else (zero, negatives, values above n,
        # extra copies) ends up in whatever slots are left over.
        for i in range(n):
            # Keep swapping until nums[i] can't go anywhere useful: it's out of range, or its
            # home slot already holds that value (it's in place, or it's a duplicate). Checking
            # the home slot, not nums[i] == i + 1, is what stops duplicates looping forever.
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                home = nums[i] - 1
                # Compute `home` first: in `nums[i], nums[nums[i] - 1] = ...` Python assigns
                # nums[i] before evaluating the second index, which then points elsewhere.
                nums[i], nums[home] = nums[home], nums[i]
        # Now nums[v - 1] == v for every v in 1..n that appears. The first slot that breaks the
        # pattern is the first missing value.
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        return n + 1  # the array holds exactly 1..n
