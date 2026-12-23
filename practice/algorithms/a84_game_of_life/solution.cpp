#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void gameOfLife(vector<vector<int>>& board) {
        // Each cell stores two generations: bit 0 is its state now, bit 1 its state next. The
        // first pass only sets bit 1, so every neighbour count still reads the current state.
        int rows = board.size(), cols = board[0].size();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                // Count the live cells in the 3 x 3 block around (r, c), clipped to the board.
                int live = 0;
                for (int nr = max(r - 1, 0); nr <= min(r + 1, rows - 1); nr++) {
                    for (int nc = max(c - 1, 0); nc <= min(c + 1, cols - 1); nc++) {
                        live += board[nr][nc] & 1;  // bit 0 only: the current state
                    }
                }
                int alive = board[r][c] & 1;
                live -= alive;  // the block included the cell itself
                // Alive next time: a birth (exactly 3) or a survivor (alive now with 2 or 3).
                if (live == 3 || (alive && live == 2)) board[r][c] |= 2;
            }
        }
        // Second pass: shift the next generation down into bit 0.
        for (auto& row : board) {
            for (int& cell : row) cell >>= 1;
        }
    }
};
