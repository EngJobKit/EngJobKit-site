#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string convert(string s, int numRows) {
        // One row: there is no zigzag, and the row index below could never turn around (row 0
        // would be both the top and the bottom). At least as many rows as characters: they all
        // sit in the first column, top to bottom. Either way, reading by rows gives s back.
        if (numRows == 1 || numRows >= (int)s.size()) return s;

        // Columns never matter, only rows: one string per row, filled in the order of s.
        vector<string> rows(numRows);
        int row = 0, step = 1;  // start at the top, moving down
        for (char ch : s) {
            rows[row] += ch;
            // Turn around after placing a character on the top or the bottom row.
            if (row == 0) step = 1;
            else if (row == numRows - 1) step = -1;
            row += step;
        }

        // Read the rows top to bottom.
        string out;
        out.reserve(s.size());
        for (const string& r : rows) out += r;
        return out;
    }
};
