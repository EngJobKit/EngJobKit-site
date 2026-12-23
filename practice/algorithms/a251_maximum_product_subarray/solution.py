class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # Kadane's idea, adapted to products. For every end position, keep both
        #   hi = the largest product of a subarray ending here, and
        #   lo = the smallest (most negative) product of a subarray ending here.
        # Both are needed because a negative number swaps them: the most negative product times
        # a negative becomes the largest product.
        #
        # Start at nums[0], not at 1: the subarray can't be empty, and 1 would beat a lone
        # negative number such as [-7].
        best = hi = lo = nums[0]
        for i in range(1, len(nums)):
            x = nums[i]
            # The subarray ending at x is x alone (which is how a 0 resets everything) or extends
            # the subarray ending at i - 1. Use the old hi and lo for both new values.
            candidates = (x, hi * x, lo * x)
            hi, lo = max(candidates), min(candidates)
            best = max(best, hi)
        return best
