#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void rotate(vector<int>& nums, int k) {
        int n = nums.size();
        k %= n;  // rotating by n changes nothing, and k can be far larger than n
        // Rotating right by k turns [A | B] (B = the last k elements) into [B | A]. Reversing the
        // whole array puts both blocks in place but backwards; reversing each block fixes that.
        // std::reverse takes a half-open range [first, last).
        reverse(nums.begin(), nums.end());
        reverse(nums.begin(), nums.begin() + k);
        reverse(nums.begin() + k, nums.end());
    }
};
