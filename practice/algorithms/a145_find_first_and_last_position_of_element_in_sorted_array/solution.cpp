#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> searchRange(vector<int>& nums, int target) {
        // The run of target starts at the first value >= target and ends just before the first
        // value > target. Two boundary searches, O(log n) whatever the run's length. (The
        // standard library's lower_bound and upper_bound, or equal_range, do the same.)
        int first = firstWhere(nums, target, false);
        if (first == (int)nums.size() || nums[first] != target) return {-1, -1};
        int last = firstWhere(nums, target, true) - 1;
        return {first, last};
    }

private:
    // The first index whose value is >= x (or > x when strict), or nums.size() if there is none.
    // The strict flag replaces searching for x + 1, which would overflow at INT_MAX.
    int firstWhere(const vector<int>& nums, int x, bool strict) {
        int lo = 0, hi = nums.size();  // half-open: nums.size() means "none"
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            bool yes = strict ? nums[mid] > x : nums[mid] >= x;
            if (yes) {
                hi = mid;  // the first yes is mid or left of it: keep looking left
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
};
