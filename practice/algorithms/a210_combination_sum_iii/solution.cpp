#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> combinationSum3(int k, int n) {
        this->k = k;
        out.clear();
        path.clear();
        backtrack(1, n);
        return out;
    }

private:
    int k = 0;
    vector<vector<int>> out;
    vector<int> path;  // the digits chosen so far, in increasing order

    // Complete `path` with digits from `start` to 9 so that they add up to `remaining`.
    void backtrack(int start, int remaining) {
        if ((int)path.size() == k) {
            // k digits: an answer only if they hit the sum exactly; never go deeper.
            if (remaining == 0) out.push_back(path);  // push_back stores a copy
            return;
        }
        for (int x = start; x <= 9; x++) {
            if (x > remaining) break;  // it would overshoot, and so would every later digit
            path.push_back(x);  // choose
            // x + 1: each digit at most once, and each set built in increasing order only.
            backtrack(x + 1, remaining - x);  // explore
            path.pop_back();  // un-choose
        }
    }
};
