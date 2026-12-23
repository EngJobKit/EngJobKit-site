class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        # Split the numbers into those that get "+" (adding up to P) and those that get "-"
        # (adding up to N). Then
        #     P - N = target   and   P + N = total
        # so P = (total + target) / 2. Every sign choice is a subset (the "+" numbers), and it
        # hits the target exactly when that subset adds up to P. So: count the subsets of nums
        # with sum P.
        total = sum(nums)
        if abs(target) > total or (total + target) % 2 == 1:
            return 0  # out of reach, or P would not be a whole number
        goal = (total + target) // 2

        # ways[a] = the number of subsets of the numbers seen so far that add up to a.
        # The empty subset adds up to 0.
        ways = [1] + [0] * goal
        for x in nums:
            # A 0/1 knapsack: each number is used at most once, so go DOWN through the sums.
            # ways[a - x] is then still the count from before x, and x can't be added twice.
            # A 0 doubles every count (ways[a] += ways[a]): it can go in the subset or not,
            # exactly like +0 and -0.
            for a in range(goal, x - 1, -1):
                ways[a] += ways[a - x]
        return ways[goal]
