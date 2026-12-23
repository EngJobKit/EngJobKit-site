import java.util.*;

class Solution {
    public int minReorder(int n, int[][] connections) {
        // Ignoring directions the roads form a tree. Hang it from town 0: every road must end up
        // pointing towards the parent, so the answer is the number of roads pointing away from 0.
        //
        // Store every road in both towns' lists with a cost for crossing it that way: road a -> b
        // gives a the entry {b, 1} (following the road) and b the entry {a, 0} (against it).
        List<List<int[]>> neighbours = new ArrayList<>();
        for (int i = 0; i < n; i++) neighbours.add(new ArrayList<>());
        for (int[] road : connections) {
            neighbours.get(road[0]).add(new int[] {road[1], 1});
            neighbours.get(road[1]).add(new int[] {road[0], 0});
        }

        // Breadth-first search from town 0, crossing roads in either direction. Stepping from a
        // reached town to a new one crosses the road from parent to child: its cost is 1 exactly
        // when it points away from town 0.
        boolean[] seen = new boolean[n];
        seen[0] = true;
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        queue.add(0);
        int reversed = 0;
        while (!queue.isEmpty()) {
            int town = queue.poll();
            for (int[] edge : neighbours.get(town)) {
                int next = edge[0];
                if (!seen[next]) {
                    seen[next] = true;
                    reversed += edge[1];
                    queue.add(next);
                }
            }
        }
        return reversed;
    }
}
