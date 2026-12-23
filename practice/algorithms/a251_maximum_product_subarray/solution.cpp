#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxProduct(vector<int>& nums) {
        // For every end position, keep both the largest (hi) and the smallest (lo) product of a
        // subarray ending there. A negative number swaps them, so both are needed.
        // Start at nums[0], not at 1: the subarray can't be empty.
        // The problem guarantees every subarray product fits in an int, so no long long is needed.
        int best = nums[0], hi = nums[0], lo = nums[0];
        for (size_t i = 1; i < nums.size(); i++) {
            int x = nums[i];
            // x alone (a 0 resets everything), or x extending the subarray ending at i - 1.
            // Compute both from the old hi and lo before overwriting either.
            int a = hi * x, b = lo * x;
            hi = max({x, a, b});
            lo = min({x, a, b});
            best = max(best, hi);
        }
        return best;
    }
};
