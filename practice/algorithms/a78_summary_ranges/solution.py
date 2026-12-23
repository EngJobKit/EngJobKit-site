class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ranges: list[str] = []
        n = len(nums)
        i = 0
        while i < n:
            # nums[i] starts a new run.
            start = nums[i]
            # The array is sorted and distinct, so if nums[i] + 1 is present at all, it's the next
            # element. Extend the run while it is.
            while i + 1 < n and nums[i + 1] == nums[i] + 1:
                i += 1
            end = nums[i]  # the run can't go further: a gap follows, or the array ends
            ranges.append(str(start) if start == end else f"{start}->{end}")
            i += 1  # the next run starts right after this one
        return ranges
