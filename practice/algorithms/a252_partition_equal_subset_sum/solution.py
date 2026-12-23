class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False  # an odd total can't be split into two equal integer sums
        # Two equal groups exist exactly when some subset adds up to half the total: the
        # elements left out then make the other half.
        target = total // 2

        # reachable[s] = some subset of the numbers seen so far adds up to exactly s.
        # Only the sum of a partial choice matters for the rest, not which numbers make it,
        # so target + 1 booleans describe every state. The empty subset makes 0.
        reachable = [True] + [False] * target
        for x in nums:
            # Walk the sums downwards: reachable[s - x] is then still the value from *before*
            # x was considered, so x is used at most once. Upwards, reachable[s - x] might
            # already include x, and x would be counted twice.
            for s in range(target, x - 1, -1):
                if reachable[s - x]:
                    reachable[s] = True
            if reachable[target]:
                return True  # no need to look at the remaining numbers
        return False
