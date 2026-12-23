#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<string>> solveNQueens(int n) {
        this->n = n;
        queens.assign(n, 0);
        cols.assign(n, false);
        // A diagonal going down to the right keeps row - col fixed (shifted by n - 1 so it
        // indexes from 0); one going down to the left keeps row + col fixed.
        diagonals.assign(2 * n - 1, false);
        antiDiagonals.assign(2 * n - 1, false);
        boards.clear();
        place(0);  // each row holds exactly one queen, so the search goes row by row
        return boards;
    }

private:
    int n = 0;
    vector<int> queens;  // queens[r] = the column of the queen in row r
    vector<bool> cols, diagonals, antiDiagonals;  // the lines that queens already occupy
    vector<vector<string>> boards;

    // Fill rows row..n-1 with queens, given the queens already in the rows above.
    void place(int row) {
        if (row == n) {
            // Every row has a queen and none attacks another: write the board out.
            vector<string> board(n, string(n, '.'));
            for (int r = 0; r < n; r++) board[r][queens[r]] = 'Q';
            boards.push_back(std::move(board));
            return;
        }
        for (int col = 0; col < n; col++) {
            int d = row - col + n - 1, a = row + col;
            if (cols[col] || diagonals[d] || antiDiagonals[a]) continue;  // attacked
            queens[row] = col;  // choose (the next placement in this row overwrites it)
            cols[col] = diagonals[d] = antiDiagonals[a] = true;
            place(row + 1);  // explore
            cols[col] = diagonals[d] = antiDiagonals[a] = false;  // un-choose
        }
    }
};
