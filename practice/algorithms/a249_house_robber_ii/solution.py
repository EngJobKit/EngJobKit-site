class Solution:
    def rob(self, nums: list[int]) -> int:
        # The ring adds one pair of neighbours to a straight street: the first and last houses.
        # They can't both be robbed, so every valid plan leaves out house 0 or house n - 1.
        # Leaving out an end breaks the ring into a straight street, so solve the straight
        # problem twice and keep the better street.
        n = len(nums)
        if n == 1:
            return nums[0]  # both streets would be empty; a lone house has no neighbour
        return max(self.rob_street(nums, 0, n - 2), self.rob_street(nums, 1, n - 1))

    def rob_street(self, nums: list[int], lo: int, hi: int) -> int:
        """House Robber on the straight street nums[lo..hi]."""
        # Walking left to right: the best total over the houses seen so far (before1), and over
        # all of them but the last one (before2). At house i, either skip it (keep before1) or
        # rob it, which rules out house i - 1 (before2 + nums[i]).
        before2 = before1 = 0
        for i in range(lo, hi + 1):
            before2, before1 = before1, max(before1, before2 + nums[i])
        return before1
