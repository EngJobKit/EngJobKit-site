class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # Every window has length k, so the largest average belongs to the largest sum: compare
        # integer sums and divide once at the end.
        window = sum(nums[:k])  # the first window, nums[0..k-1]
        best = window  # start from a real window, not 0: every sum may be negative
        for right in range(k, len(nums)):
            # Slide one step: nums[right] enters the window and nums[right - k] leaves it.
            window += nums[right] - nums[right - k]
            best = max(best, window)
        return best / k
