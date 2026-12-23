#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> updateMatrix(vector<vector<int>>& mat) {
        const int rows = mat.size(), cols = mat[0].size();

        // dist[r][c]: the answer, or -1 while no search has reached the cell. Every 0 starts in
        // the queue at distance 0: one breadth-first search from all the 0s at once.
        vector<vector<int>> dist(rows, vector<int>(cols, -1));
        queue<pair<int, int>> q;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (mat[r][c] == 0) {
                    dist[r][c] = 0;
                    q.push({r, c});
                }
            }
        }

        // Cells leave the queue in order of distance from the nearest 0, so the first visit to
        // a cell comes along a shortest path.
        while (!q.empty()) {
            auto [r, c] = q.front();  // a copy: pop() would leave a reference dangling
            q.pop();
            for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                int nr = r + dr, nc = c + dc;
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the matrix
                if (dist[nr][nc] == -1) {
                    dist[nr][nc] = dist[r][c] + 1;  // set when queued: final, and marks it seen
                    q.push({nr, nc});
                }
            }
        }
        return dist;
    }
};
