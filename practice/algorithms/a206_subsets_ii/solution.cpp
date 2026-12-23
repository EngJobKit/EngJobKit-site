#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        // Sort a copy, so that copies of a value sit side by side and a repeat can be spotted by
        // comparing an element with the one before it. The caller's vector is left alone.
        sorted = nums;
        sort(sorted.begin(), sorted.end());
        out.clear();
        path.clear();
        backtrack(0);
        return out;
    }

private:
    vector<int> sorted;
    vector<vector<int>> out;
    vector<int> path;  // the subset being built: one vector, shared by every call

    // Record the current subset, then extend it with each element from `start` on.
    void backtrack(size_t start) {
        out.push_back(path);  // every node is a distinct subset; push_back stores a copy
        for (size_t i = start; i < sorted.size(); i++) {
            // A value equal to the previous option was already tried in this place of the
            // subset. i > start, not i > 0: the first option may repeat the value chosen just
            // before (that is how [5, 5] is built).
            if (i > start && sorted[i] == sorted[i - 1]) continue;
            path.push_back(sorted[i]);  // choose
            backtrack(i + 1);           // explore: only elements to the right
            path.pop_back();            // un-choose
        }
    }
};
