#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestOnes(vector<int>& nums, int k) {
        // The longest run we can make is the longest window holding at most k zeros.
        int zeros = 0;  // zeros in the window nums[left..right]
        int left = 0, best = 0;
        for (int right = 0; right < (int)nums.size(); right++) {
            if (nums[right] == 0) zeros++;  // grow: nums[right] enters
            // Too many zeros: shrink from the left until the window is valid again.
            while (zeros > k) {
                if (nums[left] == 0) zeros--;
                left++;
            }
            best = max(best, right - left + 1);  // valid again: record it
        }
        return best;
    }
};
