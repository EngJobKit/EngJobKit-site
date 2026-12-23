#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int equalPairs(vector<vector<int>>& grid) {
        int n = grid.size();
        // How many times each distinct row occurs. vector<int> compares by contents, so it
        // works as a map key; std::map needs only operator<, which vectors have.
        map<vector<int>, int> rowCounts;
        for (const auto& row : grid) rowCounts[row]++;
        // Each column, read top to bottom, pairs with every row equal to it.
        int pairs = 0;
        vector<int> column(n);
        for (int c = 0; c < n; c++) {
            for (int r = 0; r < n; r++) column[r] = grid[r][c];
            auto it = rowCounts.find(column);  // find, not [], so misses add no entries
            if (it != rowCounts.end()) pairs += it->second;
        }
        return pairs;
    }
};
