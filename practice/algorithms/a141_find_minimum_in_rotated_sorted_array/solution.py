class Solution:
    def findMin(self, nums: list[int]) -> int:
        # The rotated array is two sorted runs: the larger values, then the smaller values ending
        # at nums[-1]. Every first-run value is larger than nums[-1] and every second-run value
        # is at most nums[-1], so "nums[i] <= nums[-1]?" reads no, ..., no, yes, ..., yes, and the
        # minimum is the first yes. (Not rotated: every answer is yes, and the first is index 0.)
        last = nums[-1]

        # Search for the first yes. The minimum's index is always inside [lo, hi]; hi starts at
        # the last index, which always answers yes.
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2  # rounds down, so mid < hi and the range always shrinks
            if nums[mid] <= last:
                hi = mid  # mid is in the second run: the minimum is mid or left of it
            else:
                lo = mid + 1  # mid is in the first run: the minimum is right of it
        return nums[lo]  # lo == hi: the first yes, the start of the second run
