import java.util.*;

class Solution {
    public int largestAltitude(int[] gain) {
        // Each altitude is the previous one plus one gain (a running prefix sum). Keep the
        // running altitude and the largest value it reaches.
        int altitude = 0;
        int highest = 0; // the start, at altitude 0, counts
        for (int step : gain) {
            altitude += step;
            highest = Math.max(highest, altitude);
        }
        return highest;
    }
}
