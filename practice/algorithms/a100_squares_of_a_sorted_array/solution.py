class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        # The largest square always comes from one of the two ends: the most negative number or
        # the most positive one. So compare the ends, place the larger square in the last free
        # slot of the result, and move that end inward. The result fills from the back.
        n = len(nums)
        result = [0] * n
        lo, hi = 0, n - 1  # the unplaced numbers are nums[lo..hi]
        for write in range(n - 1, -1, -1):  # the slot for the largest unplaced square
            if abs(nums[lo]) > abs(nums[hi]):
                result[write] = nums[lo] * nums[lo]
                lo += 1
            else:  # ties can go either way: both squares are equal
                result[write] = nums[hi] * nums[hi]
                hi -= 1
        return result
