#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findPeakElement(vector<int>& nums) {
        // The range [lo, hi] is always entered uphill and left downhill, so it always holds a
        // peak (its largest value). Move toward the uphill side, which must lead to a peak.
        int lo = 0, hi = (int)nums.size() - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;  // mid < hi, so mid + 1 is a real index
            if (nums[mid] < nums[mid + 1]) {
                lo = mid + 1;  // uphill: a peak is right of mid
            } else {
                hi = mid;  // downhill: a peak is at mid or left of it
            }
        }
        // Comparing neighbors needs no "minus infinity" sentinel, so values down to INT_MIN
        // cause no trouble.
        return lo;
    }
};
