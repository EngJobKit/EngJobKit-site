class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        best = n + 1  # longer than any real subarray means "none found yet"
        total = 0  # the sum of the window nums[left..right]
        left = 0
        for right, x in enumerate(nums):
            total += x  # grow: nums[right] enters the window
            # Shrink while the window still reaches target, recording each one. The numbers are
            # positive, so a shorter window ending here can only have a smaller sum, and a later
            # end never needs a start before left.
            while total >= target:
                best = min(best, right - left + 1)
                total -= nums[left]  # nums[left] leaves the window
                left += 1
        return best if best <= n else 0
