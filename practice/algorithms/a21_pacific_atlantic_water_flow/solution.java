import java.util.*;

class Solution {
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    private record Cell(int row, int col) {}

    public List<List<Integer>> pacificAtlantic(int[][] heights) {
        List<List<Integer>> both = new ArrayList<>();
        // No cells (the constraints rule this out, but it costs nothing).
        if (heights.length == 0 || heights[0].length == 0) return both;
        int rows = heights.length, cols = heights[0].length;

        // The Pacific touches the top row and the left column, the Atlantic the bottom row and
        // the right column.
        List<Cell> pacificEdge = new ArrayList<>(), atlanticEdge = new ArrayList<>();
        for (int c = 0; c < cols; c++) {
            pacificEdge.add(new Cell(0, c));
            atlanticEdge.add(new Cell(rows - 1, c));
        }
        for (int r = 0; r < rows; r++) {
            pacificEdge.add(new Cell(r, 0));
            atlanticEdge.add(new Cell(r, cols - 1));
        }
        // Each search has its own reached grid.
        boolean[][] pacific = climb(heights, pacificEdge);
        boolean[][] atlantic = climb(heights, atlanticEdge);

        // The cells whose water reaches both. Any order is accepted; this reads row by row.
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (pacific[r][c] && atlantic[r][c]) both.add(List.of(r, c));
            }
        }
        return both;
    }

    /**
     * Marks every cell whose water can reach one of the start cells, and so that ocean.
     *
     * <p>Water flows from a cell to a neighbour that is no higher. This walks the flow backwards:
     * from a cell, step to any neighbour that is at least as high. All the start cells go on the
     * stack at once: one search per ocean, not one per edge cell.
     */
    private boolean[][] climb(int[][] heights, List<Cell> starts) {
        int rows = heights.length, cols = heights[0].length;
        boolean[][] reached = new boolean[rows][cols];
        // An explicit stack: recursion could go rows * cols deep and overflow the call stack.
        Deque<Cell> stack = new ArrayDeque<>();
        for (Cell start : starts) {
            if (reached[start.row()][start.col()]) continue; // a corner is in two edge lists
            reached[start.row()][start.col()] = true;
            stack.push(start);
        }
        while (!stack.isEmpty()) {
            Cell cell = stack.pop();
            int r = cell.row(), c = cell.col();
            for (int[] step : STEPS) {
                int nr = r + step[0], nc = c + step[1];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue; // off the grid
                // Each cell is processed once per ocean, and the step must go uphill or level,
                // against the flow.
                if (!reached[nr][nc] && heights[nr][nc] >= heights[r][c]) {
                    reached[nr][nc] = true;
                    stack.push(new Cell(nr, nc));
                }
            }
        }
        return reached;
    }
}
