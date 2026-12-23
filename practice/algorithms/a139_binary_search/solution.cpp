#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int search(vector<int>& nums, int target) {
        // Binary search over the closed range [lo, hi]. The promise kept on every step: if target
        // is in nums, its index is inside [lo, hi].
        int lo = 0, hi = (int)nums.size() - 1;
        while (lo <= hi) {  // lo == hi still leaves one candidate to check
            int mid = lo + (hi - lo) / 2;  // (lo + hi) / 2 can overflow on huge arrays
            if (nums[mid] == target) return mid;
            if (nums[mid] < target) {
                lo = mid + 1;  // everything up to mid is smaller than target
            } else {
                hi = mid - 1;  // everything from mid on is larger than target
            }
        }
        return -1;  // the range is empty: target isn't in nums
    }
};
