import java.util.*;

class Solution {
    public int maxPoints(int[][] points) {
        int n = points.length;
        if (n <= 2) return n; // one point, or two: any two points lie on a line
        int best = 0;
        Map<Long, Integer> directions = new HashMap<>();
        for (int i = 0; i < n; i++) {
            // Group the points after points[i] by their direction from it: the same direction
            // means the same line through points[i]. Each line is counted in full when its first
            // point (in list order) is the anchor.
            directions.clear();
            int most = 0;
            for (int j = i + 1; j < n; j++) {
                int dx = points[j][0] - points[i][0];
                int dy = points[j][1] - points[i][1];
                // An exact key: the step reduced by its gcd, with dx made positive (or dy, on a
                // vertical line), so (6, 3) and (-2, -1) both become (2, 1). A double slope would
                // divide by zero on vertical lines, and Double keys tell -0.0 from 0.0.
                int g = gcd(Math.abs(dx), Math.abs(dy)); // never 0: the points are distinct
                dx /= g;
                dy /= g;
                if (dx < 0 || (dx == 0 && dy < 0)) {
                    dx = -dx;
                    dy = -dy;
                }
                // Pack both numbers into one long: dx in the high 32 bits, dy in the low 32.
                long key = ((long) dx << 32) | (dy & 0xFFFFFFFFL);
                most = Math.max(most, directions.merge(key, 1, Integer::sum));
            }
            best = Math.max(best, most + 1); // + 1 for points[i] itself
        }
        return best;
    }

    private static int gcd(int a, int b) {
        while (b != 0) {
            int t = a % b;
            a = b;
            b = t;
        }
        return a;
    }
}
