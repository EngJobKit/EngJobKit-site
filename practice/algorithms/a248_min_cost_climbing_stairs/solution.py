class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        # reach(i) = the least total fee paid to *arrive* on stair i (its own fee not paid yet).
        # Beginning on stair 0 or 1 is free: reach(0) = reach(1) = 0.
        # The last move onto stair i came from stair i - 1 or i - 2, and you paid that stair's
        # fee before climbing:
        #   reach(i) = min(reach(i - 1) + cost[i - 1], reach(i - 2) + cost[i - 2])
        # The top is "stair" n = len(cost), so the answer is reach(n).
        #
        # Each value needs only the two before it, so two variables replace the table.
        two_back, one_back = 0, 0  # reach(i - 2) and reach(i - 1), starting at reach(0), reach(1)
        for i in range(2, len(cost) + 1):
            here = min(one_back + cost[i - 1], two_back + cost[i - 2])
            two_back, one_back = one_back, here  # slide up one stair
        return one_back  # reach(n): the top
