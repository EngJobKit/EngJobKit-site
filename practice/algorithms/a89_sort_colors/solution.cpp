#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void sortColors(vector<int>& nums) {
        // Regions: [0, low) all 0s, [low, mid) all 1s, [mid, high] unexamined, (high, n) all 2s.
        // high is signed: with n = 1 and a 2, it drops to -1 and the loop must see mid > high.
        int low = 0, mid = 0, high = (int)nums.size() - 1;
        while (mid <= high) {
            if (nums[mid] == 0) {
                // Onto the end of the 0s. A 1 (or the same cell) comes back: mid moves on too.
                swap(nums[low++], nums[mid++]);
            } else if (nums[mid] == 1) {
                mid++;  // extends the 1s region as it is
            } else {
                // Onto the front of the 2s. What comes back is unexamined, so mid stays.
                swap(nums[mid], nums[high--]);
            }
        }
    }
};
