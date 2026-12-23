#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        // Read row by row, the grid is one sorted list of rows * cols values. Binary search it by
        // position without building it: position k is in row k / cols, column k % cols.
        int rows = matrix.size(), cols = matrix[0].size();
        int lo = 0, hi = rows * cols - 1;  // closed range of positions that could hold target
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            int value = matrix[mid / cols][mid % cols];  // divide by the row length, not by rows
            if (value == target) return true;
            if (value < target) {
                lo = mid + 1;  // every position up to mid holds a smaller value
            } else {
                hi = mid - 1;  // every position from mid on holds a larger value
            }
        }
        return false;
    }
};
