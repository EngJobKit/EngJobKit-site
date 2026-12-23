#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int uniquePathsWithObstacles(vector<vector<int>>& obstacleGrid) {
        // paths(r, c) = paths(r - 1, c) + paths(r, c - 1), and 0 on an obstacle. Row r reads only
        // row r - 1, so one array is enough: ways[c] still holds the count from above until we
        // update it, and ways[c - 1] already holds the count from the left.
        // The tests keep every count at most 2 * 10^9, so int is enough.
        int n = obstacleGrid[0].size();
        vector<int> ways(n, 0);
        // One way to "arrive" at the start from a virtual row above the grid; zeroed at once if
        // the start is an obstacle.
        ways[0] = 1;

        for (const vector<int>& row : obstacleGrid) {
            for (int c = 0; c < n; c++) {
                if (row[c] == 1) {
                    ways[c] = 0;  // no path enters an obstacle, so none leaves it either
                } else if (c > 0) {
                    ways[c] += ways[c - 1];  // from above (the old value) plus from the left
                }
            }
        }
        return ways[n - 1];
    }
};
