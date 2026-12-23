class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        # A subarray's sum is (the running total at its end) - (the running total just before
        # its start). So a subarray ending here sums to k exactly when some earlier running
        # total equals total - k, and the number of such subarrays is the number of earlier
        # totals with that value. A dict counts them as we go.
        seen = {0: 1}  # running total -> how many prefixes had it; the empty prefix sums to 0
        total = 0
        count = 0
        for x in nums:
            total += x
            # Look up first, then record: a subarray needs at least one element, so the current
            # prefix must not pair with itself (which matters when k == 0).
            count += seen.get(total - k, 0)
            seen[total] = seen.get(total, 0) + 1
        return count
