class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # A trade from day i to day j earns prices[j] - prices[i], which is the sum of the daily
        # changes between them. So any set of trades earns at most the sum of the positive daily
        # changes, and that sum is reachable: buy before every rise, sell right after it.
        profit = 0
        for day in range(1, len(prices)):
            rise = prices[day] - prices[day - 1]
            if rise > 0:
                profit += rise  # hold the share over this day: buy yesterday, sell today
        return profit
