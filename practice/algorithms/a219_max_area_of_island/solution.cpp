#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        const int rows = grid.size(), cols = grid[0].size();
        // seen[r][c]: some island's search has already counted this cell.
        vector<vector<bool>> seen(rows, vector<bool>(cols, false));
        int best = 0;  // no land at all leaves the answer at 0

        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1 || seen[r][c]) continue;  // water, or already measured

                // The first cell of a new island: search it, counting cells as they are popped.
                // An explicit stack, not recursion, which an island covering the grid would
                // overflow.
                seen[r][c] = true;
                vector<pair<int, int>> stack = {{r, c}};
                int area = 0;
                while (!stack.empty()) {
                    auto [cr, cc] = stack.back();  // a copy: pop_back would leave a reference dangling
                    stack.pop_back();
                    area++;
                    for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                        int nr = cr + dr, nc = cc + dc;
                        if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the map
                        if (grid[nr][nc] == 1 && !seen[nr][nc]) {
                            seen[nr][nc] = true;  // mark when pushed: no cell is pushed twice
                            stack.push_back({nr, nc});
                        }
                    }
                }
                best = max(best, area);  // the island is complete: compare it once
            }
        }
        return best;
    }
};
