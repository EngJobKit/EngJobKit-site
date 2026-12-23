#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxPoints(vector<vector<int>>& points) {
        int n = points.size();
        if (n <= 2) return n;  // one point, or two: any two points lie on a line
        int best = 0;
        unordered_map<long long, int> directions;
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
                // divide by zero on vertical lines and round nearly equal slopes together.
                int g = gcd(dx, dy);  // std::gcd is never negative, and never 0 here
                dx /= g;
                dy /= g;
                if (dx < 0 || (dx == 0 && dy < 0)) {
                    dx = -dx;
                    dy = -dy;
                }
                // Pack both numbers into one 64-bit key: dx in the high 32 bits, dy in the low 32.
                long long key = ((long long)dx << 32) | (unsigned int)dy;
                most = max(most, ++directions[key]);
            }
            best = max(best, most + 1);  // + 1 for points[i] itself
        }
        return best;
    }
};
