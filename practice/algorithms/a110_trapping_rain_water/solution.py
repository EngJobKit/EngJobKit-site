class Solution:
    def trap(self, height: list[int]) -> int:
        # The water on bar i is min(tallest bar on its left, tallest on its right) - height[i],
        # counting bar i on both sides. Only the smaller of the two maxima matters, and two
        # pointers walking inwards always know which side is smaller.
        lo, hi = 0, len(height) - 1
        left_max = right_max = 0  # tallest in height[0..lo] and in height[hi..n-1]
        water = 0
        while lo < hi:
            # Include the bars under the pointers first, so no bar's water can come out negative.
            left_max = max(left_max, height[lo])
            right_max = max(right_max, height[hi])
            if left_max < right_max:
                # Bar lo's left maximum is exactly left_max, and its right maximum is at least
                # right_max (there may be taller bars between lo and hi). The min is left_max.
                water += left_max - height[lo]
                lo += 1
            else:
                # The mirror image: bar hi's right maximum is right_max, its left maximum is at
                # least left_max >= right_max, so the min is right_max.
                water += right_max - height[hi]
                hi -= 1
        # The pointers meet on a tallest bar, which holds no water.
        return water
