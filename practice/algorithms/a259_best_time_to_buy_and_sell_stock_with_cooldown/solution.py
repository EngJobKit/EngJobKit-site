import math


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # At the end of every day you are in exactly one of three states. Keep the best profit
        # so far for each:
        #   hold: you own a share (bought today or earlier)
        #   sold: you sold today, so tomorrow is a cooldown day
        #   rest: you own nothing and are free to buy tomorrow
        # Before day 0 you own nothing and have made nothing. The other two states can't have
        # happened yet: minus infinity never wins a max, so they stay out of the way.
        hold, sold, rest = -math.inf, -math.inf, 0

        for p in prices:
            # Each state takes the best of the ways into it, from yesterday's values:
            #   hold: keep holding, or buy today (only from rest: not on a cooldown day)
            #   sold: sell today the share you held yesterday
            #   rest: keep resting, or finish yesterday's sale's cooldown
            # The tuple assignment matters: every right-hand side uses yesterday's numbers.
            hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)

        # Ending with a share is never best: its price was paid and never earned back, so not
        # buying it would have been better. The answer is the better of the two states that own
        # nothing, and rest starts at 0, so "never trade" is covered.
        return max(sold, rest)
