#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int threeSumClosest(vector<int>& nums, int target) {
        // The 3Sum walk: sort, fix the first number, and search the rest with two pointers. Each
        // move discards totals that can't be closer than the one just checked.
        vector<int> sorted = nums;  // a copy: nums is a reference to the caller's vector
        sort(sorted.begin(), sorted.end());
        int n = sorted.size();
        // A real sum to start from. A sentinel like INT_MAX would overflow in best - target when
        // target is negative.
        int best = sorted[0] + sorted[1] + sorted[2];

        for (int i = 0; i < n - 2; i++) {
            int lo = i + 1, hi = n - 1;
            while (lo < hi) {
                int total = sorted[i] + sorted[lo] + sorted[hi];
                if (abs(total - target) < abs(best - target)) best = total;
                if (total < target) {
                    lo++;  // every other partner of sorted[lo] makes the total smaller still
                } else if (total > target) {
                    hi--;  // the mirror image: sorted[hi] is done for this i
                } else {
                    return total;  // exactly on target: nothing can be closer
                }
            }
        }
        return best;
    }
};
