#include <bits/stdc++.h>
using namespace std;

class Solution {
    // The 8 moves from a cell: the 4 sides and the 4 diagonals.
    static constexpr pair<int, int> STEPS[] = {{-1, -1}, {-1, 0}, {-1, 1}, {0, -1},
                                               {0, 1},   {1, -1}, {1, 0},  {1, 1}};

public:
    int shortestPathBinaryMatrix(vector<vector<int>>& grid) {
        const int n = (int)grid.size();
        // A clear path starts and ends on clear cells.
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;

        // Breadth-first search, one level at a time: `level` holds every cell whose shortest
        // path from the start has exactly `length` cells. The first level that contains the
        // bottom-right cell gives the answer.
        vector<vector<bool>> seen(n, vector<bool>(n, false));
        seen[0][0] = true;
        vector<pair<int, int>> level = {{0, 0}};
        int length = 1;  // the path to the start is just the start: one cell
        while (!level.empty()) {
            vector<pair<int, int>> nextLevel;
            for (auto [r, c] : level) {
                if (r == n - 1 && c == n - 1) return length;
                for (auto [dr, dc] : STEPS) {
                    int nr = r + dr, nc = c + dc;
                    bool inside = 0 <= nr && nr < n && 0 <= nc && nc < n;
                    if (inside && grid[nr][nc] == 0 && !seen[nr][nc]) {
                        // Mark when discovered, not when processed: another cell of this level
                        // may share this neighbour, and must not add it a second time.
                        seen[nr][nc] = true;
                        nextLevel.push_back({nr, nc});
                    }
                }
            }
            level = std::move(nextLevel);  // hand the list over instead of copying it
            length++;
        }
        // The levels ran out without reaching the end: it is walled off.
        return -1;
    }
};
