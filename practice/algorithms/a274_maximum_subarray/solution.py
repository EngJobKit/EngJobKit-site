class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # Kadane's algorithm. cur is the largest sum of a subarray that ends at the current
        # index; best is the largest sum seen anywhere so far. Both start at nums[0]: the
        # subarray can't be empty, so an all-negative array must answer with its largest
        # element, not 0.
        best = cur = nums[0]
        for i in range(1, len(nums)):
            # The best subarray ending at i either extends the best one ending at i - 1 or
            # starts fresh at i. Extending pays only when cur > 0: a negative running sum is
            # dead weight that lowers anything built on top of it, so drop it.
            cur = max(nums[i], cur + nums[i])
            best = max(best, cur)
        return best
