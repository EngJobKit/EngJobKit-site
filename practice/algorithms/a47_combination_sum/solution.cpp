#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        // Sort a copy, so that the loop below can stop at the first candidate that is too big
        // and the caller's vector is left alone.
        sorted = candidates;
        sort(sorted.begin(), sorted.end());
        out.clear();
        path.clear();
        backtrack(0, target);
        return out;
    }

private:
    vector<int> sorted;
    vector<vector<int>> out;
    vector<int> path;  // the combination being built: one vector, shared by every call

    // Fill `remaining` in every way, using only candidates from index `start` on.
    void backtrack(size_t start, int remaining) {
        if (remaining == 0) {
            out.push_back(path);  // exactly full: push_back stores a copy
            return;
        }
        for (size_t i = start; i < sorted.size(); i++) {
            int c = sorted[i];
            if (c > remaining) break;  // it would overshoot, and so would every later one
            path.push_back(c);  // choose
            // i, not i + 1: c may be used again. Never less than i: going back to a smaller
            // candidate would build the same combination in a second order.
            backtrack(i, remaining - c);  // explore
            path.pop_back();  // un-choose
        }
    }
};
