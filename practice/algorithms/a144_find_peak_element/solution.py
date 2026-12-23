class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        # Walk uphill with binary search. The promise kept on every step: the range [lo, hi] is
        # entered uphill (lo == 0, or nums[lo - 1] < nums[lo]) and left downhill (hi is the last
        # index, or nums[hi] > nums[hi + 1]). The largest value in such a range is a peak of the
        # whole array, so the range always holds one.
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2  # rounds down, so mid < hi and mid + 1 is a real index
            if nums[mid] < nums[mid + 1]:
                # Uphill: walking right from mid + 1, the values either rise to the end (the last
                # element is a peak) or drop somewhere (just before the drop is a peak).
                lo = mid + 1
            else:
                # Downhill (neighbors are never equal): by the same argument walking left, there
                # is a peak at mid or left of it.
                hi = mid
        return lo  # one element, entered uphill and left downhill: a peak
