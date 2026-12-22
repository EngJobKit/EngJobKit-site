#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        out.clear();
        path.clear();
        backtrack(nums, 0);
        return out;
    }

private:
    vector<vector<int>> out;
    vector<int> path;  // the subset being built: one vector, shared by every call

    // Record the current subset, then extend it with each element from `start` on.
    void backtrack(const vector<int>& nums, size_t start) {
        out.push_back(path);  // every partial choice is a subset; push_back stores a copy
        for (size_t i = start; i < nums.size(); i++) {
            path.push_back(nums[i]);  // choose
            backtrack(nums, i + 1);   // explore: only elements to the right of nums[i]
            path.pop_back();          // un-choose: the next i starts from the same path
        }
        // No base case is needed: at start == nums.size() the loop does nothing.
    }
};
