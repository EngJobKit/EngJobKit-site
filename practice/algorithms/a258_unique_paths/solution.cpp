#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int uniquePaths(int m, int n) {
        // paths(r, c) = the number of routes from the top-left cell to cell (r, c). The last move
        // into (r, c) came either from above or from the left, so
        //     paths(r, c) = paths(r - 1, c) + paths(r, c - 1)
        // and the top row and left column have exactly one route each.
        //
        // One vector holds the current row: before row[c] is updated it still holds the value
        // from the row above, and row[c - 1] already holds the new value to the left.
        // int is enough: a cell never has more routes than the cells below and to the right of
        // it, so every value is at most the answer, which is at most 2 * 10^9 < INT_MAX.
        vector<int> row(n, 1);  // the top row: one route to every cell
        for (int r = 1; r < m; r++) {
            for (int c = 1; c < n; c++) {  // row[0] stays 1: the left column
                row[c] += row[c - 1];  // from above (old row[c]) + from the left (new row[c - 1])
            }
        }
        return row[n - 1];  // the bottom-right cell
    }
};
