#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxArea(vector<int>& height) {
        // Start with the widest container and narrow it. The shorter of the two walls caps the
        // water, so pairing it with any wall further in gives a narrower container that is no
        // taller: the shorter wall has already had its best container, and can be dropped.
        int lo = 0, hi = (int)height.size() - 1;
        int best = 0;
        while (lo < hi) {  // a container needs two different walls
            // At most 10^4 * 10^5 = 10^9, which fits in an int.
            int water = min(height[lo], height[hi]) * (hi - lo);
            best = max(best, water);
            if (height[lo] < height[hi]) {
                lo++;  // the left wall is shorter: retire it
            } else {
                hi--;  // the right wall is shorter (or they're equal, and either can go)
            }
        }
        return best;
    }
};
