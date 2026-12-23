#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        // Sort a copy: copies of a value end up side by side, so a repeat is spotted by comparing
        // with the element before it, and the loop can stop at the first candidate that is too
        // big. The caller's vector is left alone.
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

    // Fill `remaining` in every way, using each element from index `start` on at most once.
    void backtrack(size_t start, int remaining) {
        if (remaining == 0) {
            out.push_back(path);  // exactly full: push_back stores a copy
            return;
        }
        for (size_t i = start; i < sorted.size(); i++) {
            int c = sorted[i];
            // The same value as the previous option has already been tried in this place of the
            // combination. i > start, not i > 0: the first option may repeat the value chosen
            // just before (that is how [1, 1, 4] is built).
            if (i > start && c == sorted[i - 1]) continue;
            if (c > remaining) break;  // it would overshoot, and so would every later one
            path.push_back(c);         // choose
            backtrack(i + 1, remaining - c);  // explore: i + 1, so each element is used once
            path.pop_back();           // un-choose
        }
    }
};
