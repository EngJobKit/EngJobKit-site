#include <bits/stdc++.h>
using namespace std;

class Solution {
    using Cell = pair<int, int>;  // row, column
    using Grid = vector<vector<bool>>;

public:
    vector<vector<int>> pacificAtlantic(vector<vector<int>>& heights) {
        // No cells (the constraints rule this out, but it costs nothing).
        if (heights.empty() || heights[0].empty()) return {};
        int rows = heights.size(), cols = heights[0].size();

        // The Pacific touches the top row and the left column, the Atlantic the bottom row and
        // the right column.
        vector<Cell> pacificEdge, atlanticEdge;
        for (int c = 0; c < cols; c++) {
            pacificEdge.push_back({0, c});
            atlanticEdge.push_back({rows - 1, c});
        }
        for (int r = 0; r < rows; r++) {
            pacificEdge.push_back({r, 0});
            atlanticEdge.push_back({r, cols - 1});
        }
        // Each search has its own reached grid.
        Grid pacific = climb(heights, pacificEdge);
        Grid atlantic = climb(heights, atlanticEdge);

        // The cells whose water reaches both. Any order is accepted; this reads row by row.
        vector<vector<int>> both;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (pacific[r][c] && atlantic[r][c]) both.push_back({r, c});
            }
        }
        return both;
    }

private:
    // Marks every cell whose water can reach one of the start cells, and so that ocean.
    //
    // Water flows from a cell to a neighbour that is no higher. This walks the flow backwards:
    // from a cell, step to any neighbour that is at least as high. All the start cells go on the
    // stack at once: one search per ocean, not one per edge cell.
    Grid climb(const vector<vector<int>>& heights, const vector<Cell>& starts) {
        static constexpr int steps[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        int rows = heights.size(), cols = heights[0].size();
        Grid reached(rows, vector<bool>(cols, false));
        // An explicit stack: recursion could go rows * cols deep and overflow the call stack.
        vector<Cell> stack;
        for (auto [r, c] : starts) {
            if (reached[r][c]) continue;  // a corner is in two edge lists
            reached[r][c] = true;
            stack.push_back({r, c});
        }
        while (!stack.empty()) {
            // Copy the cell out before pop_back: a reference to it would be left dangling.
            auto [r, c] = stack.back();
            stack.pop_back();
            for (const auto& step : steps) {
                int nr = r + step[0], nc = c + step[1];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the grid
                // Each cell is processed once per ocean, and the step must go uphill or level,
                // against the flow.
                if (!reached[nr][nc] && heights[nr][nc] >= heights[r][c]) {
                    reached[nr][nc] = true;
                    stack.push_back({nr, nc});
                }
            }
        }
        return reached;
    }
};
