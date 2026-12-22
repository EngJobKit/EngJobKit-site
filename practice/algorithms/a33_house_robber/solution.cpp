#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int rob(vector<int>& nums) {
        // best(i) = the most money from houses i, i+1, ..., n-1. At house i, either
        //   rob it:  nums[i] + best(i + 2)   (house i + 1 is then off limits), or
        //   skip it: best(i + 1).
        // Past the last house there is nothing left: best(n) = best(n + 1) = 0.
        //
        // Filling best() from the last house back to the first, each step reads only the next
        // two values, so two variables replace the whole table: O(n) time, O(1) space.
        int after1 = 0, after2 = 0;  // best(i + 1) and best(i + 2)
        // i is an int, not a size_t: counting down, an unsigned i >= 0 would never be false.
        for (int i = (int)nums.size() - 1; i >= 0; i--) {
            int bestHere = max(nums[i] + after2, after1);  // rob house i, or skip it
            // Slide one house towards the front. after2 first: it needs the old after1.
            after2 = after1;
            after1 = bestHere;
        }
        return after1;  // best(0): the whole street
    }
};
