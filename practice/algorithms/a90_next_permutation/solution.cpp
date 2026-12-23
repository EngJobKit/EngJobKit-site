#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void nextPermutation(vector<int>& nums) {
        int n = nums.size();
        // Step 1: the pivot is the rightmost i with nums[i] < nums[i + 1]. The suffix after it
        // never increases, so it is already as large as it can be.
        int i = n - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) i--;
        if (i >= 0) {
            // Step 2: swap the pivot with the rightmost suffix value larger than it, the smallest
            // possible increase. Taking the rightmost keeps the suffix non-increasing.
            int j = n - 1;
            while (nums[j] <= nums[i]) j--;
            swap(nums[i], nums[j]);
        }
        // Step 3: reverse the suffix into increasing order. With no pivot (i == -1) the whole
        // vector is reversed: the largest permutation wraps round to the smallest.
        // (std::next_permutation does all of this in one call; an interviewer wants it by hand.)
        reverse(nums.begin() + (i + 1), nums.end());
    }
};
