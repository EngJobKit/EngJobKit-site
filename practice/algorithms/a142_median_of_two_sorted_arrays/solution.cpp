#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    double findMedianSortedArrays(vector<int>& nums1, vector<int>& nums2) {
        // Search the shorter array, so j = half - i always stays inside the other one.
        if (nums1.size() > nums2.size()) return findMedianSortedArrays(nums2, nums1);
        const vector<int>& a = nums1;
        const vector<int>& b = nums2;
        int m = a.size(), n = b.size();
        int half = (m + n + 1) / 2;  // the lower half's size: the first i of a, j = half - i of b

        // The first i that isn't "too few" (b[j - 1] > a[i]). The test reads yes, ..., no, ...,
        // and i = m is never too few. Inside the loop i < m and j >= 1, so no index falls off.
        int lo = 0, hi = m;
        while (lo < hi) {
            int i = lo + (hi - lo) / 2;
            int j = half - i;
            if (b[j - 1] > a[i]) {
                lo = i + 1;  // too few from a
            } else {
                hi = i;  // not too few: the answer is i or smaller
            }
        }
        int i = lo, j = half - lo;
        // That split is right. Values are within 10^6, so INT_MIN and INT_MAX are safe stand-ins
        // for minus and plus infinity at the ends.
        int leftMax = max(i > 0 ? a[i - 1] : INT_MIN, j > 0 ? b[j - 1] : INT_MIN);
        if ((m + n) % 2 == 1) return leftMax;
        int rightMin = min(i < m ? a[i] : INT_MAX, j < n ? b[j] : INT_MAX);
        // Both halves are non-empty here. Divide by 2.0: int division would truncate 4.5 to 4.
        return ((long long)leftMax + rightMin) / 2.0;
    }
};
