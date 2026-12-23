#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int removeElement(vector<int>& nums, int val) {
        // Read and write pointers: every element is read once, and each one that isn't val is
        // copied to the next write position. Everything before write is the answer so far.
        int write = 0;
        for (int x : nums) {
            // write never passes the element being read, so this never overwrites one that
            // hasn't been read yet.
            if (x != val) nums[write++] = x;
        }
        return write;  // the kept elements fill nums[0..write - 1]
    }
};
