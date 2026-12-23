class Solution:
    def mySqrt(self, x: int) -> int:
        # Binary search on the answer. "Is r * r <= x?" reads yes, ..., yes, no, ... as r grows,
        # and we want the LAST yes. The answer is always inside [lo, hi]: it is at least 0, and
        # at most x, since x * x >= x for every x >= 0.
        lo, hi = 0, x
        while lo < hi:
            # Round up. With lo = mid below, rounding down would give mid == lo when
            # hi == lo + 1, and a yes there would leave the range unchanged forever.
            mid = (lo + hi + 1) // 2
            if mid * mid <= x:
                lo = mid  # a yes: mid fits, and might be the last one that does (keep it)
            else:
                hi = mid - 1  # a no: mid and everything above it are too big
        return lo  # lo == hi: the largest r with r * r <= x
