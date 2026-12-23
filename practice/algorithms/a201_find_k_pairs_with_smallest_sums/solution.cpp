#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> kSmallestPairs(vector<int>& nums1, vector<int>& nums2, int k) {
        // Think of a grid: row i, column j holds nums1[i] + nums2[j]. Every row is sorted, so the k
        // smallest cells come from merging the rows. Heap entries are (sum, i, j): the next unused
        // cell of each row in play. A sum is at most 2 * 10^9 in absolute value: it fits in an int.
        using Cell = tuple<int, int, int>;
        // priority_queue is a max-heap; greater<> turns it into a min-heap on the tuple.
        priority_queue<Cell, vector<Cell>, greater<Cell>> heap;
        // Only the first min(k, nums1.size()) rows can matter.
        for (int i = 0; i < min(k, (int)nums1.size()); i++) heap.push({nums1[i] + nums2[0], i, 0});

        vector<vector<int>> pairs;
        while (!heap.empty()) {
            auto [sum, i, j] = heap.top();  // the smallest cell not taken yet
            heap.pop();
            pairs.push_back({nums1[i], nums2[j]});  // the answer holds values, not positions
            if ((int)pairs.size() == k) break;
            // The next cell of the same row becomes that row's candidate.
            if (j + 1 < (int)nums2.size()) heap.push({nums1[i] + nums2[j + 1], i, j + 1});
        }
        return pairs;
    }
};
