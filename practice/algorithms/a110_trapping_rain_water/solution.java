import java.util.*;

class Solution {
    public int trap(int[] height) {
        // The water on bar i is min(tallest bar on its left, tallest on its right) - height[i],
        // counting bar i on both sides. Only the smaller of the two maxima matters, and two
        // pointers walking inwards always know which side is smaller.
        int lo = 0, hi = height.length - 1;
        int leftMax = 0, rightMax = 0; // tallest in height[0..lo] and in height[hi..n-1]
        int water = 0; // under 2 * 10^4 bars * 10^5 = 2 * 10^9, which fits in an int
        while (lo < hi) {
            // Include the bars under the pointers first, so no bar's water can come out negative.
            leftMax = Math.max(leftMax, height[lo]);
            rightMax = Math.max(rightMax, height[hi]);
            if (leftMax < rightMax) {
                // Bar lo's left maximum is exactly leftMax, and its right maximum is at least
                // rightMax (there may be taller bars between lo and hi). The min is leftMax.
                water += leftMax - height[lo];
                lo++;
            } else {
                // The mirror image: the min for bar hi is rightMax.
                water += rightMax - height[hi];
                hi--;
            }
        }
        // The pointers meet on a tallest bar, which holds no water.
        return water;
    }
}
