import java.util.*;

class Solution {
    public int[] spiralOrder(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        int[] out = new int[m * n];
        int k = 0;
        // The unvisited cells always form the rectangle rows top..bottom, columns left..right.
        int top = 0, bottom = m - 1, left = 0, right = n - 1;
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; c++) out[k++] = matrix[top][c]; // top row, rightwards
            top++;
            for (int r = top; r <= bottom; r++) out[k++] = matrix[r][right]; // right column, down
            right--;
            // A single-row or single-column ring is used up by now: check before walking back.
            if (top <= bottom) {
                for (int c = right; c >= left; c--) out[k++] = matrix[bottom][c]; // bottom row
                bottom--;
            }
            if (left <= right) {
                for (int r = bottom; r >= top; r--) out[k++] = matrix[r][left]; // left column, up
                left++;
            }
        }
        return out;
    }
}
