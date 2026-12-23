import java.util.*;

class Solution {
    public int findMinArrowShots(int[][] points) {
        // Go through the balloons by right end, and shoot each arrow at the end of the first
        // balloon it has to burst: every other balloon ends at or after that point.
        // comparingInt compares the values; a[1] - b[1] would overflow on this range (values
        // up to 2^31 - 1 in size, either sign) and sort the balloons in the wrong order.
        int[][] balloons = points.clone();
        Arrays.sort(balloons, Comparator.comparingInt(p -> p[1]));
        // Start from the first balloon rather than a sentinel "before everything", so there is
        // no question of which value is small enough.
        int arrows = 1;
        int arrow = balloons[0][1];
        for (int[] balloon : balloons) {
            if (balloon[0] > arrow) {  // starts after the arrow: missed (ends are included)
                arrows++;
                arrow = balloon[1];
            }
        }
        return arrows;
    }
}
