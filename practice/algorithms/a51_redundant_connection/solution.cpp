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
    vector<int> findRedundantConnection(vector<vector<int>>& edges) {
        // n edges on n connected nodes make exactly one loop. Add the edges in order: the first
        // one whose ends are already connected completes the loop, so it is the loop's last edge.
        UnionFind groups(edges.size() + 1);  // nodes are 1..n: index 0 is never used
        for (const vector<int>& edge : edges) {
            if (!groups.unite(edge[0], edge[1])) return edge;
        }
        return {};  // never reached: n edges can't join n nodes without making a loop
    }
};
