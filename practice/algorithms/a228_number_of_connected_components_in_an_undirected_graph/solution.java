import java.util.*;

class Solution {
    public int countComponents(int n, int[][] edges) {
        // An adjacency list with one entry per node, so nodes without edges are included.
        List<List<Integer>> neighbors = new ArrayList<>();
        for (int i = 0; i < n; i++) neighbors.add(new ArrayList<>());
        for (int[] edge : edges) {
            neighbors.get(edge[0]).add(edge[1]); // undirected: each edge goes in both lists
            neighbors.get(edge[1]).add(edge[0]);
        }

        // One seen array shared by every search, so each node is explored once in total.
        boolean[] seen = new boolean[n];
        int components = 0;
        ArrayDeque<Integer> stack = new ArrayDeque<>(); // explicit stack: no deep recursion
        for (int start = 0; start < n; start++) {
            if (seen[start]) continue; // an earlier search reached it: its component is counted
            // No earlier search reached start, so it is in a new component. Search from it to
            // mark the whole component.
            components++;
            seen[start] = true;
            stack.push(start);
            while (!stack.isEmpty()) {
                int node = stack.pop();
                for (int next : neighbors.get(node)) {
                    if (!seen[next]) {
                        seen[next] = true; // mark when pushed, so no node is pushed twice
                        stack.push(next);
                    }
                }
            }
        }
        return components;
    }
}
