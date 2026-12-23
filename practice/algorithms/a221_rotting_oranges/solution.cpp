#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        const int rows = grid.size(), cols = grid[0].size();

        // Every rotten orange is a source; count the fresh ones to know when the rot is done.
        int fresh = 0;
        vector<pair<int, int>> wave;  // the oranges that turned rotten most recently
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 1) fresh++;
                else if (grid[r][c] == 2) wave.push_back({r, c});
            }
        }

        // Multi-source breadth-first search, one wave per minute.
        int minutes = 0;
        while (!wave.empty() && fresh > 0) {
            vector<pair<int, int>> nextWave;
            for (auto [r, c] : wave) {
                for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                    int nr = r + dr, nc = c + dc;
                    if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the crate
                    if (grid[nr][nc] == 1) {
                        grid[nr][nc] = 2;  // rot it now, so no other orange of this wave adds it
                        fresh--;
                        nextWave.push_back({nr, nc});
                    }
                }
            }
            wave = std::move(nextWave);  // hand the list over instead of copying it
            minutes++;                   // this minute's wave has spread
        }

        // Fresh oranges left once the waves run out can never rot.
        return fresh == 0 ? minutes : -1;
    }
};
