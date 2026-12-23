#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> permute(vector<int>& nums) {
        out.clear();
        path.clear();
        used.assign(nums.size(), false);
        backtrack(nums);
        return out;
    }

private:
    vector<vector<int>> out;
    vector<int> path;   // the permutation being built: one vector, shared by every call
    vector<bool> used;  // used[i]: nums[i] is already in path

    // Fill the remaining places of `path` in every way, with the elements not used yet.
    void backtrack(const vector<int>& nums) {
        if (path.size() == nums.size()) {
            out.push_back(path);  // every element placed: push_back stores a copy
            return;
        }
        // Every index, not a start index onwards: an element left of the last one chosen may
        // still come next, as long as it isn't in the path yet.
        for (size_t i = 0; i < nums.size(); i++) {
            if (used[i]) continue;
            used[i] = true;  // choose
            path.push_back(nums[i]);
            backtrack(nums);  // explore
            path.pop_back();  // un-choose: the element leaves the path
            used[i] = false;  // and is free again for the next branch
        }
    }
};
