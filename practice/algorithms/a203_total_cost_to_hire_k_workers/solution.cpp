#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    long long totalCost(vector<int>& costs, int k, int candidates) {
        // Two min-heaps hold the costs of the workers the rules look at: the front window and the
        // back window. priority_queue is a max-heap by default; greater<int> makes a min-heap.
        priority_queue<int, vector<int>, greater<int>> front, back;
        int left = 0, right = (int)costs.size() - 1;  // the next unseen worker from each end
        long long total = 0;  // up to 10^5 hires of up to 10^9 each: needs 64 bits

        for (int round = 0; round < k; round++) {
            // Top up both windows, only while the pointers haven't crossed, so no worker is ever
            // in both heaps.
            while ((int)front.size() < candidates && left <= right) front.push(costs[left++]);
            while ((int)back.size() < candidates && left <= right) back.push(costs[right--]);

            // Hire the cheaper root; a tie goes to the front (smaller index). One heap can be
            // empty near the end.
            if (!back.empty() && (front.empty() || back.top() < front.top())) {
                total += back.top();
                back.pop();
            } else {
                total += front.top();
                front.pop();
            }
        }
        return total;
    }
};
