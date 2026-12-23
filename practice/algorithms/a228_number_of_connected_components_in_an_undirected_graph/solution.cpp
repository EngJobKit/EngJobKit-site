#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countComponents(int n, vector<vector<int>>& edges) {
        // An adjacency list with one entry per node, so nodes without edges are included.
        vector<vector<int>> neighbors(n);
        for (const vector<int>& edge : edges) {
            neighbors[edge[0]].push_back(edge[1]);  // undirected: each edge goes in both lists
            neighbors[edge[1]].push_back(edge[0]);
        }

        // One seen vector shared by every search, so each node is explored once in total.
        vector<bool> seen(n, false);
        int components = 0;
        vector<int> stack;  // explicit stack: no deep recursion
        for (int start = 0; start < n; start++) {
            if (seen[start]) continue;  // an earlier search reached it: its component is counted
            // No earlier search reached start, so it is in a new component. Search from it to
            // mark the whole component.
            components++;
            seen[start] = true;
            stack.push_back(start);
            while (!stack.empty()) {
                int node = stack.back();
                stack.pop_back();
                for (int next : neighbors[node]) {
                    if (!seen[next]) {
                        seen[next] = true;  // mark when pushed, so no node is pushed twice
                        stack.push_back(next);
                    }
                }
            }
        }
        return components;
    }
};
