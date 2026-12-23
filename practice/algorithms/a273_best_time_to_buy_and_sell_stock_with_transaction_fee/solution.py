class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        # Two states at the end of each day, each the best profit so far (money spent on a share
        # counts as negative):
        #   hold: holding one share
        #   cash: holding nothing
        # Day 0 starts it: either we bought on day 0, or we did nothing.
        hold, cash = -prices[0], 0

        for p in prices:
            # Keep holding, or buy today with the cash we have.
            hold = max(hold, cash - p)
            # Keep the cash, or sell today and pay the fee. This reads the hold just updated, so
            # it allows buying and selling on the same day, but that only loses the fee: harmless.
            cash = max(cash, hold + p - fee)

        # Holding a share at the end is never better than not having bought it.
        return cash
