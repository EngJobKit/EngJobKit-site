#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<string> summaryRanges(vector<int>& nums) {
        vector<string> ranges;
        size_t n = nums.size(), i = 0;
        while (i < n) {
            // nums[i] starts a new run.
            int start = nums[i];
            // The array is sorted and distinct, so if nums[i] + 1 is present at all, it's the next
            // element. Extend the run while it is. nums[i] + 1 can't overflow (which would be
            // undefined behaviour): it is only computed when a larger int, nums[i + 1], exists.
            while (i + 1 < n && nums[i + 1] == nums[i] + 1) i++;
            int end = nums[i];  // a gap follows, or the array ends
            ranges.push_back(start == end ? to_string(start)
                                          : to_string(start) + "->" + to_string(end));
            i++;  // the next run starts right after this one
        }
        return ranges;
    }
};
