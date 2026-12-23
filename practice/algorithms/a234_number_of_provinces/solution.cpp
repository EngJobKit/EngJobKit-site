#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findCircleNum(vector<vector<int>>& isConnected) {
        // The matrix is an undirected graph: city i and city j share an edge when
        // isConnected[i][j] is 1. A province is a connected component, so count the components.
        int n = isConnected.size();
        vector<bool> visited(n, false);  // shared by every search: a city is claimed once
        int provinces = 0;
        vector<int> stack;

        for (int start = 0; start < n; start++) {
            if (visited[start]) continue;  // an earlier search reached it: already counted

            // No earlier search reached this city: a new province. Mark all of it.
            provinces++;
            visited[start] = true;
            stack.push_back(start);
            while (!stack.empty()) {
                const vector<int>& row = isConnected[stack.back()];
                stack.pop_back();
                // A city's neighbours are the 1s in its row.
                for (int other = 0; other < n; other++) {
                    if (row[other] == 1 && !visited[other]) {
                        visited[other] = true;  // mark on push, so no city is pushed twice
                        stack.push_back(other);
                    }
                }
            }
        }
        return provinces;
    }
};
