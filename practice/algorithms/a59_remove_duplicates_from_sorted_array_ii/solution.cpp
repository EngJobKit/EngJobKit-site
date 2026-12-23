#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        // nums[0..write - 1] is the answer so far. The input is sorted, so x already has two
        // copies in the answer exactly when it equals nums[write - 2]: compare with the answer,
        // not with the original neighbours, which earlier writes may have overwritten.
        int write = 0;
        for (int x : nums) {
            // x is a copy, so overwriting nums[write] (never past the element being read) is safe.
            if (write < 2 || x != nums[write - 2]) nums[write++] = x;
        }
        return write;
    }
};
