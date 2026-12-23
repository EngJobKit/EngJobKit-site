import java.util.*;

class Solution {
    public int equalPairs(int[][] grid) {
        int n = grid.length;
        // How many times each distinct row occurs. A List<Integer> key hashes and compares by
        // its contents (an int[] would compare by identity, so equal rows wouldn't match).
        Map<List<Integer>, Integer> rowCounts = new HashMap<>();
        for (int[] row : grid) {
            List<Integer> key = new ArrayList<>(n);
            for (int value : row) key.add(value);
            rowCounts.merge(key, 1, Integer::sum);
        }
        // Each column, read top to bottom, pairs with every row equal to it.
        int pairs = 0;
        for (int c = 0; c < n; c++) {
            List<Integer> column = new ArrayList<>(n);
            for (int r = 0; r < n; r++) column.add(grid[r][c]);
            pairs += rowCounts.getOrDefault(column, 0);
        }
        return pairs;
    }
}
