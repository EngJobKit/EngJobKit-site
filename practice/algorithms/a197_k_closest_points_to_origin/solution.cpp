#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> kClosest(vector<vector<int>>& points, int k) {
        // A max-heap of the k closest points seen so far, keyed on squared distance: the root is
        // the FARTHEST kept point, the one a closer newcomer pushes out. Entries are
        // (x*x + y*y, index into points); priority_queue is a max-heap by default and compares
        // pairs by their first field, then the second. The squared distance fits in an int.
        priority_queue<pair<int, int>> heap;

        for (int i = 0; i < (int)points.size(); i++) {
            int d = points[i][0] * points[i][0] + points[i][1] * points[i][1];
            if ((int)heap.size() < k) {
                heap.push({d, i});  // still filling up to k points
            } else if (d < heap.top().first) {
                // Closer than the farthest kept point: it takes that point's place.
                heap.pop();
                heap.push({d, i});
            }
            // Otherwise k kept points are at least as close: this one can't be in the answer.
        }

        // The heap holds exactly the k closest points; the order doesn't matter.
        vector<vector<int>> result;
        while (!heap.empty()) {
            result.push_back(points[heap.top().second]);
            heap.pop();
        }
        return result;
    }
};
