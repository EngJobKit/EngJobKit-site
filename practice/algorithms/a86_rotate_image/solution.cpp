#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void rotate(vector<vector<int>>& matrix) {
        // A quarter turn clockwise sends (r, c) to (c, n - 1 - r): a flip over the main
        // diagonal, (r, c) -> (c, r), followed by a left-right mirror, (c, r) -> (c, n - 1 - r).
        int n = matrix.size();
        // Transpose: swap each cell above the diagonal with its mirror. Starting c at r + 1
        // swaps each pair once; swapping every pair twice would undo it.
        for (int r = 0; r < n; r++) {
            for (int c = r + 1; c < n; c++) swap(matrix[r][c], matrix[c][r]);
        }
        // Mirror each row in place.
        for (auto& row : matrix) reverse(row.begin(), row.end());
    }
};
