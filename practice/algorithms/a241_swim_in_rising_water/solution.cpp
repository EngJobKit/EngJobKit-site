#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int swimInWater(vector<vector<int>>& grid) {
        int n = grid.size();
        // Dijkstra where a route costs its highest square: the heap holds {earliest time you can
        // stand on the square, row, col}, and the square that floods first is expanded first.
        vector<vector<bool>> seen(n, vector<bool>(n, false));
        seen[0][0] = true;
        priority_queue<tuple<int, int, int>, vector<tuple<int, int, int>>, greater<>> heap;
        heap.push({grid[0][0], 0, 0});  // the start must flood first
        const int moves[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

        while (!heap.empty()) {
            auto [time, r, c] = heap.top();
            heap.pop();
            if (r == n - 1 && c == n - 1) return time;  // times come out in increasing order

            for (const auto& m : moves) {
                int nr = r + m[0], nc = c + m[1];
                if (nr < 0 || nr >= n || nc < 0 || nc >= n || seen[nr][nc]) continue;
                // Entering costs only that square, and squares are popped in order of time, so
                // the first push already has the best time: marking on push is safe.
                seen[nr][nc] = true;
                heap.push({max(time, grid[nr][nc]), nr, nc});
            }
        }
        return -1;  // never reached: in the end every square is under water
    }
};
