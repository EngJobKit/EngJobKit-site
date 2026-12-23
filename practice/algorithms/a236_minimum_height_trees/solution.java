import java.util.*;

class Solution {
    public int[] findMinHeightTrees(int n, int[][] edges) {
        // With one node, or two joined by an edge, every node is a best root.
        if (n == 1) return new int[] {0};
        if (n == 2) return new int[] {0, 1};

        List<List<Integer>> neighbours = new ArrayList<>();
        for (int v = 0; v < n; v++) neighbours.add(new ArrayList<>());
        int[] degree = new int[n];
        for (int[] e : edges) {
            neighbours.get(e[0]).add(e[1]);
            neighbours.get(e[1]).add(e[0]);
            degree[e[0]]++;
            degree[e[1]]++;
        }

        // Removing all the leaves at once lowers every remaining node's height by exactly one,
        // so the best roots stay the best. Peel one layer at a time until at most two remain.
        List<Integer> leaves = new ArrayList<>();
        for (int v = 0; v < n; v++) {
            if (degree[v] == 1) leaves.add(v);
        }
        int remaining = n;
        while (remaining > 2) {
            remaining -= leaves.size();
            List<Integer> nextLeaves = new ArrayList<>();
            for (int leaf : leaves) {
                degree[leaf] = 0; // peeled: it no longer counts as anyone's neighbour
                for (int nb : neighbours.get(leaf)) {
                    if (degree[nb] > 0 && --degree[nb] == 1) nextLeaves.add(nb);
                }
            }
            leaves = nextLeaves;
        }

        // The middle node or the two middle nodes of the longest path.
        int[] centre = new int[leaves.size()];
        for (int i = 0; i < centre.length; i++) centre[i] = leaves.get(i);
        return centre;
    }
}
