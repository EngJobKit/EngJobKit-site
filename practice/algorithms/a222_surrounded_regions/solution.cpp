#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void solve(vector<vector<string>>& board) {
        const int rows = board.size(), cols = board[0].size();

        // Every "O" connected to the border survives. Start from all the border "O"s at once
        // and mark everything they reach as safe ("S").
        vector<pair<int, int>> stack;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                bool onBorder = r == 0 || r == rows - 1 || c == 0 || c == cols - 1;
                if (onBorder && board[r][c] == "O") {
                    board[r][c] = "S";  // mark when pushed, so no cell is pushed twice
                    stack.push_back({r, c});
                }
            }
        }

        // One search from all the border cells together, with an explicit stack: a region can
        // wind through the whole board, and recursion that deep overflows the call stack.
        while (!stack.empty()) {
            auto [r, c] = stack.back();  // a copy: pop_back would leave a reference dangling
            stack.pop_back();
            for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                int nr = r + dr, nc = c + dc;
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the board
                if (board[nr][nc] == "O") {
                    board[nr][nc] = "S";
                    stack.push_back({nr, nc});
                }
            }
        }

        // An unmarked "O" never reached the border: capture it. Safe cells go back to "O".
        for (auto& row : board) {
            for (auto& cell : row) {
                if (cell == "O") cell = "X";
                else if (cell == "S") cell = "O";
            }
        }
    }
};
