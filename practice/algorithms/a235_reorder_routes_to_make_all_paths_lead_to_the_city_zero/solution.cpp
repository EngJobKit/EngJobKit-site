#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minReorder(int n, vector<vector<int>>& connections) {
        // Ignoring directions the roads form a tree. Hang it from town 0: every road must end up
        // pointing towards the parent, so the answer is the number of roads pointing away from 0.
        //
        // Store every road in both towns' lists with a cost for crossing it that way: road a -> b
        // gives a the entry {b, 1} (following the road) and b the entry {a, 0} (against it).
        vector<vector<pair<int, int>>> neighbours(n);
        for (const vector<int>& road : connections) {
            neighbours[road[0]].push_back({road[1], 1});
            neighbours[road[1]].push_back({road[0], 0});
        }

        // Breadth-first search from town 0, crossing roads in either direction. Stepping from a
        // reached town to a new one crosses the road from parent to child: its cost is 1 exactly
        // when it points away from town 0.
        vector<bool> seen(n, false);
        seen[0] = true;
        queue<int> q;
        q.push(0);
        int reversed = 0;
        while (!q.empty()) {
            int town = q.front();
            q.pop();
            for (auto [next, cost] : neighbours[town]) {
                if (!seen[next]) {
                    seen[next] = true;
                    reversed += cost;
                    q.push(next);
                }
            }
        }
        return reversed;
    }
};
