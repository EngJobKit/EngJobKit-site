#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int numIslands(vector<vector<string>>& grid) {
        const int rows = grid.size(), cols = grid[0].size();
        int islands = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                // Water, or land that an earlier island's search already sank.
                if (grid[r][c] != "1") continue;

                // Land that no earlier search reached: the first cell of a new island.
                islands++;

                // Flood the whole island and sink it ("1" -> "0"), so the scan never counts its
                // cells again. An explicit stack, not recursion: one island can fill the whole
                // grid, and recursion that deep overflows the call stack.
                grid[r][c] = "0";
                vector<pair<int, int>> stack = {{r, c}};
                while (!stack.empty()) {
                    auto [cr, cc] = stack.back();  // a copy: pop_back would leave a reference dangling
                    stack.pop_back();
                    for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                        int nr = cr + dr, nc = cc + dc;
                        if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the map
                        if (grid[nr][nc] == "1") {
                            grid[nr][nc] = "0";  // sink when pushed, so no cell is pushed twice
                            stack.push_back({nr, nc});
                        }
                    }
                }
            }
        }
        return islands;
    }
};
