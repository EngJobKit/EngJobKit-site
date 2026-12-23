#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        // A subarray ending at i sums to k exactly when an earlier running total equals
        // total - k, so count the earlier totals by value as we go.
        // int is wide enough: |total| <= 2 * 10^7, and the answer fits by the constraints.
        unordered_map<int, int> seen;
        seen.reserve(nums.size() + 1);  // avoids rehashing as the map grows
        seen[0] = 1;  // the empty prefix sums to 0, so subarrays starting at index 0 count
        int total = 0, count = 0;
        for (int x : nums) {
            total += x;
            // find, not seen[total - k]: [] would insert a zero entry for every miss.
            auto it = seen.find(total - k);
            if (it != seen.end()) count += it->second;
            seen[total]++;  // record after the lookup (k may be 0)
        }
        return count;
    }
};
