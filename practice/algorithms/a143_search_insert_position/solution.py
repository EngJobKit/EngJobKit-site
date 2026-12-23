class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        # The answer, found or not, is the first index whose value is >= target (the "lower
        # bound"), or len(nums) if every value is smaller. Along nums, "nums[i] >= target?" reads
        # no, ..., no, yes, ..., yes, so binary search for the first yes.
        #
        # Half-open range: hi starts one past the end, because len(nums) is a possible answer.
        # The promise: the first yes (or len(nums)) is always inside [lo, hi].
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2  # rounds down, so mid < hi and nums[mid] exists
            if nums[mid] >= target:
                hi = mid  # a yes: the first yes is mid or left of it (keep mid)
            else:
                lo = mid + 1  # a no: so is everything left of mid
        return lo  # lo == hi: the first yes, or len(nums) if there was none
