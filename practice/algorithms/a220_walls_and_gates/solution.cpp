#include <bits/stdc++.h>
using namespace std;

class Solution {
    static constexpr int EMPTY = INT_MAX;  // 2147483647: a room not reached (yet)

public:
    void wallsAndGates(vector<vector<int>>& rooms) {
        const int rows = rooms.size(), cols = rooms[0].size();

        // Multi-source breadth-first search: every gate starts in the queue at distance 0, so
        // rooms come out in order of distance from their nearest gate.
        queue<pair<int, int>> q;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (rooms[r][c] == 0) q.push({r, c});
            }
        }

        while (!q.empty()) {
            auto [r, c] = q.front();  // a copy: pop() would leave a reference dangling
            q.pop();
            for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                int nr = r + dr, nc = c + dc;
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the plan
                // Only a room no search has reached: walls and gates never change, and a room
                // that has a distance got it from a gate at least as close.
                if (rooms[nr][nc] == EMPTY) {
                    rooms[nr][nc] = rooms[r][c] + 1;  // the grid itself stores the distances
                    q.push({nr, nc});
                }
            }
        }
        // Rooms no gate can reach still hold EMPTY, as required.
    }
};
