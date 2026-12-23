#include <bits/stdc++.h>
using namespace std;

class DetectSquares {
    // Coordinates run from 0 to 1000, so a table can count the copies of every point. It's a
    // vector (on the heap): four megabytes is too much for the stack.
    static constexpr int SIZE = 1001;
    vector<int> copies = vector<int>(SIZE * SIZE);
    vector<vector<int>> columns = vector<vector<int>>(SIZE);  // x -> its distinct y values

    int copiesAt(int x, int y) const {
        return x >= 0 && x < SIZE ? copies[x * SIZE + y] : 0;  // off the grid: no points there
    }

public:
    DetectSquares() {}

    void add(vector<int>& point) {
        int x = point[0], y = point[1];
        if (copies[x * SIZE + y]++ == 0) columns[x].push_back(y);  // a new y for this column
    }

    int count(vector<int>& point) {
        int x = point[0], y = point[1];
        int total = 0;
        // The corner in the same column, (x, py), fixes the side d; the square lies to the
        // right of the column or to the left.
        for (int py : columns[x]) {
            int d = py - y;
            if (d == 0) continue;  // a square needs a positive side
            int above = copies[x * SIZE + py];
            total += above * (copiesAt(x + d, y) * copiesAt(x + d, py) +
                              copiesAt(x - d, y) * copiesAt(x - d, py));
        }
        return total;
    }
};
