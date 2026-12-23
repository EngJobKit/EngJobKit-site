class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        # The best run either doesn't wrap (an ordinary subarray: Kadane's algorithm) or wraps
        # around the end. A wrapping run leaves out a middle run that doesn't wrap, so its sum is
        # total - (that middle run's sum), largest when the middle run's sum is smallest.
        # One pass runs Kadane twice side by side: once for the largest sum, once for the
        # smallest.
        total = 0
        cur_max = cur_min = 0  # best and worst sum of a run ending at the current element
        best_max = best_min = nums[0]  # best and worst sum of any run so far
        for x in nums:
            # A run ending at x either extends the run ending just before it, or starts at x.
            cur_max = max(cur_max + x, x)
            best_max = max(best_max, cur_max)
            cur_min = min(cur_min + x, x)
            best_min = min(best_min, cur_min)
            total += x

        if best_max < 0:
            # Every number is negative. Then the smallest run is the whole array, and
            # total - best_min = 0 would be the empty subarray, which isn't allowed.
            return best_max
        return max(best_max, total - best_min)
