#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int searchInsert(vector<int>& nums, int target) {
        // The first index with nums[i] >= target, or nums.size() if there is none. Half-open
        // range: hi starts one past the end, since nums.size() is a possible answer.
        // (This is std::lower_bound(nums.begin(), nums.end(), target) - nums.begin().)
        int lo = 0, hi = nums.size();
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;  // rounds down, so mid < hi and nums[mid] exists
            if (nums[mid] >= target) {
                hi = mid;  // a yes: the answer is mid or left of it
            } else {
                lo = mid + 1;  // a no: the answer is right of mid
            }
        }
        return lo;
    }
};
