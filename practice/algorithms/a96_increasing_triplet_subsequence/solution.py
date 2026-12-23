import math


class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        # Two numbers summarize everything seen so far:
        #   first:  the smallest value so far (the best start for a pair).
        #   second: the smallest value so far that has a smaller value somewhere before it (the
        #           best end for an increasing pair). The lower it is, the easier it is to beat.
        first = second = math.inf
        for x in nums:
            if x <= first:
                # A new smallest value. It may sit after `second`, which is fine: `second` still
                # had a smaller value before it, and that's all a triple needs.
                first = x
            elif x <= second:
                # first < x: an increasing pair ending at x, with a lower end than before.
                second = x
            else:
                # second < x, and something before `second` was smaller: a triple.
                return True
        # <= in both tests keeps equal values out: 2, 2, 2 is not increasing.
        return False
