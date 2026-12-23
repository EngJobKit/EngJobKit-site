#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        // The answer is the longest window holding at most one 0 (the deleted element), minus 1.
        int lastZero = -1;  // index of the most recent 0, or -1 if none yet
        int left = 0;  // the window nums[left..right] holds at most one 0
        int best = 0;
        for (int right = 0; right < (int)nums.size(); right++) {
            if (nums[right] == 0) {
                // A second 0 would enter: the window starts just after the older one.
                left = lastZero + 1;
                lastZero = right;
            }
            best = max(best, right - left);  // the window's length minus the deleted element
        }
        return best;
    }
};
