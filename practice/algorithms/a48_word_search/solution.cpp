#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool exist(vector<vector<string>>& board, string word) {
        for (int r = 0; r < (int)board.size(); r++) {
            for (int c = 0; c < (int)board[0].size(); c++) {
                if (search(board, word, r, c, 0)) return true;  // any cell can be the start
            }
        }
        return false;
    }

private:
    // Can word from index k on be spelled by a walk from (r, c) that avoids the cells in use?
    bool search(vector<vector<string>>& board, const string& word, int r, int c, size_t k) {
        // Check the letter first: a mismatch cuts off every walk that goes on from here.
        // A cell on the current walk holds '#', which no letter equals, so it fails too.
        char& cell = board[r][c][0];  // a reference, so writing to it changes the board
        if (cell != word[k]) return false;
        if (k + 1 == word.size()) return true;  // that was the last letter
        cell = '#';  // choose: this cell is in use for the rest of the walk
        const int rows = board.size(), cols = board[0].size();
        bool found = false;
        for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
            int nr = r + dr, nc = c + dc;
            bool inside = nr >= 0 && nr < rows && nc >= 0 && nc < cols;
            if (inside && search(board, word, nr, nc, k + 1)) {
                found = true;
                break;  // one way is enough
            }
        }
        cell = word[k];  // un-choose, found or not: another walk may need this cell
        return found;
    }
};
