#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int majorityElement(vector<int>& nums) {
        // Boyer-Moore voting: each element cancels one element with a different value. The
        // majority has more copies than all other values together, so it's what survives.
        int candidate = nums[0];
        int count = 0;  // copies of candidate not yet cancelled
        for (int x : nums) {
            if (count == 0) candidate = x;  // everything so far cancelled out: start over
            count += (x == candidate) ? 1 : -1;
        }
        // A majority is guaranteed. Without that, count candidate's copies to confirm it.
        return candidate;
    }
};
