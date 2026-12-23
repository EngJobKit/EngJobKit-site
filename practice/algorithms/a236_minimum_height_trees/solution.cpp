#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> findMinHeightTrees(int n, vector<vector<int>>& edges) {
        // With one node, or two joined by an edge, every node is a best root.
        if (n <= 2) {
            vector<int> all(n);
            iota(all.begin(), all.end(), 0);
            return all;
        }

        vector<vector<int>> neighbours(n);
        vector<int> degree(n, 0);
        for (const vector<int>& e : edges) {
            neighbours[e[0]].push_back(e[1]);
            neighbours[e[1]].push_back(e[0]);
            degree[e[0]]++;
            degree[e[1]]++;
        }

        // Removing all the leaves at once lowers every remaining node's height by exactly one,
        // so the best roots stay the best. Peel one layer at a time until at most two remain.
        vector<int> leaves;
        for (int v = 0; v < n; v++) {
            if (degree[v] == 1) leaves.push_back(v);
        }
        int remaining = n;
        while (remaining > 2) {
            remaining -= leaves.size();
            vector<int> nextLeaves;
            for (int leaf : leaves) {
                degree[leaf] = 0;  // peeled: it no longer counts as anyone's neighbour
                for (int nb : neighbours[leaf]) {
                    if (degree[nb] > 0 && --degree[nb] == 1) nextLeaves.push_back(nb);
                }
            }
            leaves.swap(nextLeaves);
        }
        // The middle node or the two middle nodes of the longest path.
        return leaves;
    }
};
