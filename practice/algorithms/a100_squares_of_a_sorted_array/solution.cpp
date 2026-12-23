#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> sortedSquares(vector<int>& nums) {
        // The largest square always comes from one of the two ends, so compare the ends, put the
        // larger square in the last free slot, and move that end inward. Squares are at most
        // 10^8, so int is wide enough.
        int n = nums.size();
        vector<int> result(n);
        int lo = 0, hi = n - 1;  // the unplaced numbers are nums[lo..hi]
        for (int write = n - 1; write >= 0; write--) {
            if (abs(nums[lo]) > abs(nums[hi])) {
                result[write] = nums[lo] * nums[lo];
                lo++;
            } else {  // on a tie either end works: the squares are equal
                result[write] = nums[hi] * nums[hi];
                hi--;
            }
        }
        return result;
    }
};
