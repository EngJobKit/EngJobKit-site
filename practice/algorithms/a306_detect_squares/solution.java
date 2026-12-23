import java.util.*;

class DetectSquares {
    // Coordinates run from 0 to 1000, so a table can count the copies of every point.
    private static final int SIZE = 1001;
    private final int[][] copies = new int[SIZE][SIZE];
    // x -> the distinct y values of the points in that column.
    private final List<List<Integer>> columns = new ArrayList<>();

    public DetectSquares() {
        for (int x = 0; x < SIZE; x++) columns.add(new ArrayList<>());
    }

    public void add(int[] point) {
        int x = point[0], y = point[1];
        if (copies[x][y]++ == 0) columns.get(x).add(y);  // a new y for this column
    }

    private int copiesAt(int x, int y) {
        return x >= 0 && x < SIZE ? copies[x][y] : 0;  // off the grid: no points there
    }

    public int count(int[] point) {
        int x = point[0], y = point[1];
        int total = 0;
        // The corner in the same column, (x, py), fixes the side d; the square lies to the
        // right of the column or to the left.
        for (int py : columns.get(x)) {
            int d = py - y;
            if (d == 0) continue;  // a square needs a positive side
            int above = copies[x][py];
            total += above * (copiesAt(x + d, y) * copiesAt(x + d, py)
                    + copiesAt(x - d, y) * copiesAt(x - d, py));
        }
        return total;
    }
}
