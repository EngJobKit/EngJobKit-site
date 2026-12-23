class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        # One pass to get the total. Then, at each index, the sum to the right is whatever the
        # total has left once the left side and nums[i] itself are taken out:
        #     right = total - left - nums[i]
        # so a single running sum of the left side answers the question for every index.
        total = sum(nums)
        left = 0  # sum of nums[0..i-1]: nothing yet, so 0
        for i, x in enumerate(nums):
            if left == total - left - x:
                return i  # the first match is the leftmost pivot
            left += x  # only now does nums[i] join the left side, for index i + 1
        return -1
