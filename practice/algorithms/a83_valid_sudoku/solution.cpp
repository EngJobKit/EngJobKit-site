#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isValidSudoku(vector<vector<string>>& board) {
        // seen[group][d] records whether digit d has appeared in that row, column or box yet.
        // The digits are 1 to 9, so a fixed array of flags does the job of a set.
        bool rows[9][10] = {}, cols[9][10] = {}, boxes[9][10] = {};
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                char cell = board[r][c][0];
                if (cell == '.') continue;  // an empty cell can't clash with anything
                int d = cell - '0';
                // Boxes are numbered 0 to 8, left to right, top to bottom.
                int box = (r / 3) * 3 + c / 3;
                if (rows[r][d] || cols[c][d] || boxes[box][d]) return false;
                rows[r][d] = cols[c][d] = boxes[box][d] = true;
            }
        }
        return true;
    }
};
