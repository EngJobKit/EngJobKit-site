class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        # Count each 1 as +1 and each 0 as -1. A subarray holds as many 0s as 1s exactly when
        # its values add up to 0, which happens exactly when the running balance is the same
        # just before the subarray starts and at its last element.
        # first_seen maps a balance to the first index where the running balance had it. The
        # balance before any element is 0, "at index -1", so subarrays starting at 0 count too.
        first_seen = {0: -1}
        balance = 0
        best = 0
        for i, x in enumerate(nums):
            balance += 1 if x == 1 else -1
            if balance in first_seen:
                # nums[first_seen[balance] + 1 .. i] sums to 0: it's balanced.
                best = max(best, i - first_seen[balance])
            else:
                # Record only the first index: the earliest start gives the longest subarray, so
                # a later index with the same balance must not overwrite it.
                first_seen[balance] = i
        return best
