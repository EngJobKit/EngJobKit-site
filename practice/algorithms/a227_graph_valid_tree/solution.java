import java.util.*;

class Solution {
    public boolean validTree(int n, int[][] edges) {
        // A tree on n nodes has exactly n - 1 edges. Fewer can't connect everything, and more
        // must close a loop.
        if (edges.length != n - 1) return false;

        // With exactly n - 1 edges, "no loop" is enough: each edge that doesn't close a loop
        // joins two groups, so n - 1 of them merge the n single nodes into one group.
        UnionFind groups = new UnionFind(n);
        for (int[] edge : edges) {
            if (!groups.union(edge[0], edge[1])) return false; // this edge closes a loop
        }
        return true;
    }

    private static class UnionFind {
        private final int[] parent;
        private final int[] size; // nodes in the group (kept up to date for roots only)

        UnionFind(int n) {
            parent = new int[n];
            size = new int[n];
            for (int i = 0; i < n; i++) parent[i] = i; // every node starts as its own root
            Arrays.fill(size, 1);
        }

        // The root stands for the whole group: two nodes are connected if their roots are equal.
        int find(int x) {
            while (parent[x] != x) {
                parent[x] = parent[parent[x]]; // path halving: skip a level as we climb
                x = parent[x];
            }
            return x;
        }

        // Merges the groups of a and b. Returns false if they were already connected.
        boolean union(int a, int b) {
            int ra = find(a), rb = find(b);
            if (ra == rb) return false;
            if (size[ra] < size[rb]) {
                int swap = ra;
                ra = rb;
                rb = swap;
            }
            parent[rb] = ra; // the smaller tree goes under the larger, so paths stay short
            size[ra] += size[rb];
            return true;
        }
    }
}
