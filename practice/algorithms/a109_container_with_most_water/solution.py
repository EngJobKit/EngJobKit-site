class Solution:
    def maxArea(self, height: list[int]) -> int:
        # Start with the widest container and narrow it. The shorter of the two walls caps the
        # water, so pairing it with any wall further in gives a narrower container that is no
        # taller: the shorter wall has already had its best container, and can be dropped.
        lo, hi = 0, len(height) - 1
        best = 0
        while lo < hi:  # a container needs two different walls
            water = min(height[lo], height[hi]) * (hi - lo)  # hi - lo is the distance between them
            best = max(best, water)
            if height[lo] < height[hi]:
                lo += 1  # the left wall is shorter: retire it
            else:
                hi -= 1  # the right wall is shorter (or they're equal, and either can go)
        return best
