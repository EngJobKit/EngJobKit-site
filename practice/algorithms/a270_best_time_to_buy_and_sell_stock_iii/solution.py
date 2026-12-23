import math


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # Four states, one per step of "buy, sell, buy, sell". Each holds the best profit so far
        # (cash spent counts as negative) for someone who has finished that step by today:
        #   buy1:  holding the first share
        #   sell1: sold the first share, not holding
        #   buy2:  holding the second share (bought after the first was sold)
        #   sell2: sold the second share
        # Holding states start at minus infinity: impossible before the first day.
        buy1 = buy2 = -math.inf
        sell1 = sell2 = 0

        for p in prices:
            # Each state either keeps yesterday's value (do nothing today) or comes from the
            # step before it with today's trade. Updating in this order lets a state read the
            # value its predecessor reached *today*, which amounts to buying and selling on the
            # same day: a profit of 0, so it never creates money, and it lets a plan with fewer
            # trades show up in sell2 too.
            buy1 = max(buy1, -p)  # buy the first share today
            sell1 = max(sell1, buy1 + p)  # sell it today
            buy2 = max(buy2, sell1 - p)  # buy the second share with the first trade's profit
            sell2 = max(sell2, buy2 + p)  # sell it today

        # sell2 >= sell1 >= 0, so this covers two trades, one trade and none.
        return sell2
