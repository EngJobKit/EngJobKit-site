#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxCoins(vector<int>& nums) {
        // Pad the row with a 1 at each end: a missing neighbor counts as 1, and the padding
        // balloons are never burst, so every real balloon always has two neighbors.
        vector<int> vals;
        vals.reserve(nums.size() + 2);
        vals.push_back(1);
        vals.insert(vals.end(), nums.begin(), nums.end());
        vals.push_back(1);
        int n = vals.size();

        // best[left][right] = the most coins from bursting every balloon strictly between left
        // and right, while those two are still there; 0 for adjacent positions.
        vector<vector<int>> best(n, vector<int>(n, 0));

        // Choose the balloon k that bursts LAST between left and right: until then it is a wall,
        // so its two sides are independent, and when it bursts its neighbors are left and right.
        // Both sides are shorter intervals, so fill by gap = right - left, shortest first.
        // The largest answer is about 3 * 10^8 (300 bursts of at most 100^3), so int is enough.
        for (int gap = 2; gap < n; gap++) {
            for (int left = 0; left + gap < n; left++) {
                int right = left + gap;
                int ends = vals[left] * vals[right];
                int most = 0;
                for (int k = left + 1; k < right; k++) {
                    most = max(most, best[left][k] + best[k][right] + ends * vals[k]);
                }
                best[left][right] = most;
            }
        }
        return best[0][n - 1];  // the whole row lies between the two padding balloons
    }
};
