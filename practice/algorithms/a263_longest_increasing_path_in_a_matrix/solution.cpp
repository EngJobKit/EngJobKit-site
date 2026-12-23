#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestIncreasingPath(vector<vector<int>>& matrix) {
        int rows = matrix.size(), cols = matrix[0].size();
        // longest[r][c] = the longest increasing path that starts at (r, c):
        //     1 + the largest longest[] among the strictly larger neighbours (1 if there are none).
        vector<vector<int>> longest(rows, vector<int>(cols, 1));

        // Every cell depends only on larger neighbours, so visit the cells from the largest value
        // down: sorting by value is a topological order of the uphill steps.
        vector<array<int, 3>> cells;  // {value, row, column}
        cells.reserve(rows * cols);
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                cells.push_back({matrix[r][c], r, c});
            }
        }
        sort(cells.begin(), cells.end(), greater<>());  // largest value first

        const int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
        int answer = 0;
        for (auto [value, r, c] : cells) {
            int best = 1;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && matrix[nr][nc] > value) {
                    best = max(best, 1 + longest[nr][nc]);  // already final: a larger value
                }
            }
            longest[r][c] = best;
            answer = max(answer, best);
        }
        // No recursion, so even a path that snakes through all 40,000 cells can't overflow the
        // stack, which a recursive search would in the browser.
        return answer;
    }
};
