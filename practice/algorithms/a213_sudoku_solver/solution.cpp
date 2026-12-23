#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void solveSudoku(vector<vector<string>>& board) {
        b_ = &board;
        rows.fill(0);
        cols.fill(0);
        boxes.fill(0);
        empty.clear();
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                if (board[r][c] == ".") {
                    empty.push_back(r * 9 + c);
                } else {
                    int bit = 1 << (board[r][c][0] - '0');
                    rows[r] |= bit;
                    cols[c] |= bit;
                    boxes[box(r, c)] |= bit;
                }
            }
        }
        count = empty.size();
        solve();
    }

private:
    // The digits used in each row, column and 3 x 3 box, as bitmasks: bit d is set when digit
    // d is there.
    array<int, 9> rows{}, cols{}, boxes{};
    vector<int> empty;  // the cells still to fill, as r * 9 + c: empty[0..count) are unfilled
    int count = 0;
    vector<vector<string>>* b_ = nullptr;

    static int box(int r, int c) { return (r / 3) * 3 + c / 3; }

    // Fill every empty cell and return true, or return false with everything as it was.
    bool solve() {
        if (count == 0) return true;
        // Fill the most constrained cell next: the one with the fewest digits left.
        int best = 0, bestOptions = 0, fewest = 10;
        for (int i = 0; i < count; i++) {
            int r = empty[i] / 9, c = empty[i] % 9;
            int options = ~(rows[r] | cols[c] | boxes[box(r, c)]) & 0x3FE;  // bits 1 to 9
            int k = __builtin_popcount(options);
            if (k < fewest) {
                best = i;
                bestOptions = options;
                fewest = k;
                if (k <= 1) break;  // forced, or a dead end: nothing beats it
            }
        }
        // Swap the cell to the end of the unfilled part and shrink it; count++ puts it back.
        swap(empty[best], empty[count - 1]);
        int cell = empty[--count];
        int r = cell / 9, c = cell % 9, b = box(r, c);
        string& slot = (*b_)[r][c];
        for (int options = bestOptions; options; options &= options - 1) {
            int bit = options & -options;  // the smallest digit left
            rows[r] |= bit;
            cols[c] |= bit;
            boxes[b] |= bit;
            slot = string(1, char('0' + __builtin_ctz(bit)));
            if (solve()) return true;  // stop: going on would undo the solution
            rows[r] ^= bit;
            cols[c] ^= bit;
            boxes[b] ^= bit;
        }
        slot = ".";  // no digit works: an earlier choice was wrong
        count++;
        return false;
    }
};
