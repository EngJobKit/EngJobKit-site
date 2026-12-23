#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int nearestExit(vector<vector<string>>& maze, vector<int>& entrance) {
        const int rows = maze.size(), cols = maze[0].size();

        // Breadth-first search from the entrance, one level at a time: `level` holds every cell
        // exactly `steps` moves away, so the first exit found is a nearest one.
        vector<vector<bool>> seen(rows, vector<bool>(cols, false));
        seen[entrance[0]][entrance[1]] = true;  // never "discovered", so never an exit
        vector<pair<int, int>> level = {{entrance[0], entrance[1]}};
        int steps = 0;
        while (!level.empty()) {
            steps++;  // every cell discovered from this level is `steps` moves away
            vector<pair<int, int>> nextLevel;
            for (auto [r, c] : level) {
                for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                    int nr = r + dr, nc = c + dc;
                    if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the grid
                    if (maze[nr][nc] == "+" || seen[nr][nc]) continue;
                    if (nr == 0 || nr == rows - 1 || nc == 0 || nc == cols - 1) {
                        return steps;  // an empty border cell: the nearest exit
                    }
                    seen[nr][nc] = true;  // mark when discovered, so nothing is queued twice
                    nextLevel.push_back({nr, nc});
                }
            }
            level = std::move(nextLevel);  // hand the list over instead of copying it
        }
        return -1;  // the search ran out of cells without meeting the border
    }
};
