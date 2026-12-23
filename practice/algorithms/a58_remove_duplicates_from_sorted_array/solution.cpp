#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        // Sorted, so copies of a value are adjacent: a value is new exactly when it differs
        // from the last value kept, nums[write - 1].
        int write = 1;  // nums[0] is always kept (there is at least one element)
        for (int read = 1; read < (int)nums.size(); read++) {
            if (nums[read] != nums[write - 1]) {
                nums[write++] = nums[read];  // write <= read: nothing unread is overwritten
            }
        }
        return write;  // nums[0..write - 1] holds each value once, in increasing order
    }
};
