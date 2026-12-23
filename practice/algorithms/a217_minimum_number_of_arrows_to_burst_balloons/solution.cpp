#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findMinArrowShots(vector<vector<int>>& points) {
        // Go through the balloons by right end, and shoot each arrow at the end of the first
        // balloon it has to burst: every other balloon ends at or after that point.
        // Compare with <, never with a[1] - b[1], which overflows on this range (values up to
        // 2^31 - 1 in size, either sign).
        vector<vector<int>> balloons = points;
        sort(balloons.begin(), balloons.end(),
             [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });
        // Start from the first balloon rather than a sentinel "before everything", so there is
        // no question of which value is small enough.
        int arrows = 1;
        int arrow = balloons[0][1];
        for (const vector<int>& balloon : balloons) {
            if (balloon[0] > arrow) {  // starts after the arrow: missed (ends are included)
                arrows++;
                arrow = balloon[1];
            }
        }
        return arrows;
    }
};
