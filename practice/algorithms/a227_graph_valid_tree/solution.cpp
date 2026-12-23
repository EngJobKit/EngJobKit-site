#include <bits/stdc++.h>
using namespace std;

class UnionFind {
public:
    // Every node starts as its own root, alone in its group.
    explicit UnionFind(int n) : parent(n), size(n, 1) { iota(parent.begin(), parent.end(), 0); }

    // The root stands for the whole group: two nodes are connected if their roots are equal.
    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];  // path halving: skip a level as we climb
            x = parent[x];
        }
        return x;
    }

    // Merges the groups of a and b. Returns false if they were already connected.
    bool unite(int a, int b) {  // "union" is a C++ keyword
        int ra = find(a), rb = find(b);
        if (ra == rb) return false;
        if (size[ra] < size[rb]) swap(ra, rb);
        parent[rb] = ra;  // the smaller tree goes under the larger, so paths stay short
        size[ra] += size[rb];
        return true;
    }

private:
    vector<int> parent;
    vector<int> size;  // nodes in the group (kept up to date for roots only)
};

class Solution {
public:
    bool validTree(int n, vector<vector<int>>& edges) {
        // A tree on n nodes has exactly n - 1 edges. Fewer can't connect everything, and more
        // must close a loop.
        if ((int)edges.size() != n - 1) return false;

        // With exactly n - 1 edges, "no loop" is enough: each edge that doesn't close a loop
        // joins two groups, so n - 1 of them merge the n single nodes into one group.
        UnionFind groups(n);
        for (const vector<int>& edge : edges) {
            if (!groups.unite(edge[0], edge[1])) return false;  // this edge closes a loop
        }
        return true;
    }
};
