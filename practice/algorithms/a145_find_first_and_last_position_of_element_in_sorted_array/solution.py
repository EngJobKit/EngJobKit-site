class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # All copies of target form one run. Its start is the first index with a value
        # >= target; its end is one before the first index with a value > target. The values are
        # integers, so "> target" is the same as ">= target + 1", and one helper does both.
        first = self.first_at_least(nums, target)
        # first_at_least always returns a position, the place target would go. It's a real
        # occurrence only if it's inside nums and holds target.
        if first == len(nums) or nums[first] != target:
            return [-1, -1]
        last = self.first_at_least(nums, target + 1) - 1
        return [first, last]

    def first_at_least(self, nums: list[int], x: int) -> int:
        # The first index i with nums[i] >= x, or len(nums) if there is none (bisect_left).
        # "nums[i] >= x?" reads no, ..., no, yes, ..., yes, and the answer stays inside [lo, hi].
        lo, hi = 0, len(nums)  # half-open: len(nums) means "no value is that large"
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] >= x:
                # A yes. Even if nums[mid] == x, an earlier copy may exist: keep looking left,
                # keeping mid. This is what makes it land on the first copy, not any copy.
                hi = mid
            else:
                lo = mid + 1  # a no: the first yes is right of mid
        return lo
