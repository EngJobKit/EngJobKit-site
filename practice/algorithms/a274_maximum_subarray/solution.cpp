#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        // Kadane's algorithm. cur: the largest sum of a subarray ending at index i.
        // best: the largest anywhere. Start at nums[0], not 0: the subarray can't be empty.
        int best = nums[0], cur = nums[0];
        for (size_t i = 1; i < nums.size(); i++) {
            // Extend the run ending at i - 1, or drop it (when it's negative) and start at i.
            cur = max(nums[i], cur + nums[i]);
            best = max(best, cur);
        }
        return best;
    }
};
