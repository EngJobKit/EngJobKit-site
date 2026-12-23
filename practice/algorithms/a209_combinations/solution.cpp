#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> combine(int n, int k) {
        this->n = n;
        this->k = k;
        out.clear();
        path.clear();
        backtrack(1);
        return out;
    }

private:
    int n = 0, k = 0;
    vector<vector<int>> out;
    vector<int> path;  // the combination being built, in increasing order

    // Complete `path` in every way, choosing numbers from `start` to n.
    void backtrack(int start) {
        if ((int)path.size() == k) {
            out.push_back(path);  // k numbers: push_back stores a copy; go no deeper
            return;
        }
        int need = k - (int)path.size();
        // The next number is followed by need - 1 bigger ones, all at most n, so it can be at
        // most n - need + 1: a bigger one leaves too few numbers to finish.
        for (int x = start; x <= n - need + 1; x++) {
            path.push_back(x);  // choose
            backtrack(x + 1);   // explore: only bigger numbers
            path.pop_back();    // un-choose
        }
    }
};
