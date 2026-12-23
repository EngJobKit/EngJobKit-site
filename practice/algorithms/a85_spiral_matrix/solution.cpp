#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& matrix) {
        vector<int> out;
        out.reserve(matrix.size() * matrix[0].size());
        // The unvisited cells always form the rectangle rows top..bottom, columns left..right.
        int top = 0, bottom = (int)matrix.size() - 1;
        int left = 0, right = (int)matrix[0].size() - 1;
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; c++) out.push_back(matrix[top][c]);  // top row
            top++;
            for (int r = top; r <= bottom; r++) out.push_back(matrix[r][right]);  // right column
            right--;
            // A single-row or single-column ring is used up by now: check before walking back.
            if (top <= bottom) {
                for (int c = right; c >= left; c--) out.push_back(matrix[bottom][c]);  // bottom
                bottom--;
            }
            if (left <= right) {
                for (int r = bottom; r >= top; r--) out.push_back(matrix[r][left]);  // left, up
                left++;
            }
        }
        return out;
    }
};
