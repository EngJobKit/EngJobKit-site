#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        // Kahn's algorithm: keep taking a course whose prerequisites have all been taken.
        // unlocks[b] lists the courses that need b, and missing[a] counts the prerequisites of a
        // not taken yet. One entry per course, so courses that appear in no pair are covered too.
        vector<vector<int>> unlocks(numCourses);
        vector<int> missing(numCourses, 0);
        for (const vector<int>& pair : prerequisites) {
            unlocks[pair[1]].push_back(pair[0]);
            missing[pair[0]]++;
        }

        // The courses with nothing missing can be taken right away.
        queue<int> ready;
        for (int c = 0; c < numCourses; c++) {
            if (missing[c] == 0) ready.push(c);
        }
        vector<int> order;
        order.reserve(numCourses);
        while (!ready.empty()) {
            int course = ready.front();
            ready.pop();
            order.push_back(course);  // every prerequisite of course is already in order
            // Taking course can only make the courses it unlocks ready, so only check those.
            for (int next : unlocks[course]) {
                if (--missing[next] == 0) ready.push(next);
            }
        }

        // A course on a cycle, or after one, never reaches 0 missing, so it is never taken.
        // Then no complete order exists: return an empty vector rather than the partial one.
        if ((int)order.size() != numCourses) return {};
        return order;
    }
};
