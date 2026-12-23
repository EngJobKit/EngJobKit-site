#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxSubarraySumCircular(vector<int>& nums) {
        // The best run either doesn't wrap (Kadane's algorithm) or wraps around the end. A
        // wrapping run leaves out a middle run that doesn't wrap, so its sum is
        // total - (middle run's sum): largest when the middle run's sum is smallest.
        // Every sum here is at most 3 * 10^4 * 3 * 10^4 = 9 * 10^8 in size, so int is enough.
        int total = 0;
        int curMax = 0, curMin = 0;                // best and worst run ending here
        int bestMax = nums[0], bestMin = nums[0];  // best and worst run so far
        for (int x : nums) {
            curMax = max(curMax + x, x);
            bestMax = max(bestMax, curMax);
            curMin = min(curMin + x, x);
            bestMin = min(bestMin, curMin);
            total += x;
        }
        // All negative: total - bestMin would be the empty subarray, which isn't allowed.
        if (bestMax < 0) return bestMax;
        return max(bestMax, total - bestMin);
    }
};
