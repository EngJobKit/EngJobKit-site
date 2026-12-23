class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        # The range 0..n is known in advance, and so is its total: 0 + 1 + ... + n is
        # n * (n + 1) / 2 (pair the first number with the last, the second with the second to
        # last, ...). The list holds every number of the range except one, so its sum falls short
        # of that total by exactly the missing number.
        expected = n * (n + 1) // 2
        return expected - sum(nums)
