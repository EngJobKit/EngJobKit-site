import math
from itertools import pairwise


class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)

        # Each trade needs its own rising stretch of days, and n days have at most n // 2 of
        # them. So when k reaches n // 2 the limit never binds, and the best plan takes every
        # rise from one day to the next. Checking this first also keeps a huge k (up to 10^9)
        # from allocating huge arrays below.
        if k >= n // 2:
            return sum(max(0, today - yesterday) for yesterday, today in pairwise(prices))

        # buy[t]  = best profit so far while holding the share of trade t (money spent counts
        #           as negative); minus infinity until a buy is possible.
        # sell[t] = best profit so far with at most t trades completed and nothing held.
        # sell[0] stays 0: no trades, no profit.
        buy = [-math.inf] * (k + 1)
        sell = [0] * (k + 1)

        for p in prices:
            for t in range(1, k + 1):
                # Keep yesterday's value, or make this step today. buy[t] spends today's price
                # out of the best profit after t - 1 trades; sell[t] cashes in the share of
                # trade t. Reading values already updated today means buying and selling on the
                # same day, which adds 0, so "at most t trades" comes for free.
                buy[t] = max(buy[t], sell[t - 1] - p)
                sell[t] = max(sell[t], buy[t] + p)

        return sell[k]
