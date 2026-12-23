#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findMin(vector<int>& nums) {
        // Two sorted runs: every first-run value is larger than the last element, every
        // second-run value is at most the last element. "nums[i] <= last?" flips from no to yes
        // exactly once, at the minimum (or is always yes when the array isn't rotated).
        int last = nums.back();
        int lo = 0, hi = (int)nums.size() - 1;  // the minimum's index is always in [lo, hi]
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;  // rounds down, so mid < hi and the range shrinks
            if (nums[mid] <= last) {
                hi = mid;  // second run: the minimum is mid or left of it
            } else {
                lo = mid + 1;  // first run: the minimum is right of it
            }
        }
        return nums[lo];
    }
};
