import java.util.*;

class Solution {
    public int[] findRedundantConnection(int[][] edges) {
        // n edges on n connected nodes make exactly one loop. Add the edges in order: the first
        // one whose ends are already connected completes the loop, so it is the loop's last edge.
        UnionFind groups = new UnionFind(edges.length + 1); // nodes are 1..n: index 0 is never used
        for (int[] edge : edges) {
            if (!groups.union(edge[0], edge[1])) return edge;
        }
        return new int[0]; // never reached: n edges can't join n nodes without making a loop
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
