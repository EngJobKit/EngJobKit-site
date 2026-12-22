#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        // Every element to the left of i: value -> index. Looking a value up is O(1) on average,
        // which replaces the brute force's inner loop.
        unordered_map<int, int> seen;
        for (int i = 0; i < (int)nums.size(); i++) {
            // The only value that completes a pair with nums[i]. Both numbers are within 10^9 of
            // zero, so the difference is within 2 * 10^9 and still fits in an int.
            int need = target - nums[i];
            // find, not seen[need]: operator[] would insert a missing key with index 0.
            auto it = seen.find(need);
            if (it != seen.end()) {
                // seen holds only earlier elements, so this is never nums[i] paired with itself.
                return {it->second, i};
            }
            seen[nums[i]] = i;  // record it after the lookup, for the elements still to come
        }
        return {};  // not reached: every input has exactly one answer
    }
};
