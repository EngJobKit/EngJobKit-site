class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        # The balloon that ends first needs some arrow at or before its end. Shooting exactly at
        # its end is never worse: every other balloon ends at or after that point, so moving the
        # arrow left can only miss more of them. So go through the balloons by right end.
        balloons = sorted(points, key=lambda p: p[1])
        arrows = 1
        arrow = balloons[0][1]  # the first arrow, at the end of the balloon that ends first
        for start, end in balloons[1:]:
            # This balloon ends at or after the arrow (sorted by end), so the arrow is inside it
            # exactly when the balloon starts at or before the arrow. Ends included: a balloon
            # that starts right at the arrow is burst.
            if start > arrow:
                # Missed: it's the first balloon not yet burst that ends earliest, so the same
                # reasoning puts the next arrow at its end.
                arrows += 1
                arrow = end
        return arrows
