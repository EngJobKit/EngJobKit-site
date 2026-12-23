import java.util.*;

class Solution {
    public int snakesAndLadders(int[][] board) {
        int n = board.length;
        int last = n * n;

        // Undo the zigzag: jump[s] is where square s sends you (-1 for an ordinary square).
        // The bottom row holds squares 1 to n, left to right; each row above runs the other way.
        int[] jump = new int[last + 1];
        int square = 1;
        for (int i = 0; i < n; i++) {
            int[] row = board[n - 1 - i];
            for (int j = 0; j < n; j++) {
                jump[square++] = row[i % 2 == 0 ? j : n - 1 - j];
            }
        }

        // BFS from square 1: moves[s] is the fewest moves that leave you resting on square s,
        // or -1 if not reached yet. The first time BFS reaches a square is the fewest moves.
        int[] moves = new int[last + 1];
        Arrays.fill(moves, -1);
        moves[1] = 0;
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        queue.add(1);
        while (!queue.isEmpty()) {
            int from = queue.poll();
            for (int roll = 1; roll <= 6 && from + roll <= last; roll++) {
                int landing = from + roll;
                // Follow a ladder or snake if there is one, but only one.
                int rest = jump[landing] != -1 ? jump[landing] : landing;
                if (moves[rest] == -1) {
                    moves[rest] = moves[from] + 1;
                    if (rest == last) return moves[rest];
                    queue.add(rest);
                }
            }
        }
        return -1; // every reachable square explored without reaching the last one
    }
}
