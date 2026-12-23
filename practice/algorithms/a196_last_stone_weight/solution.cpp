#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int lastStoneWeight(vector<int>& stones) {
        // priority_queue is a max-heap by default, so the heaviest stone is on top. Building it
        // from the whole range at once is O(n), like heapify.
        priority_queue<int> heap(stones.begin(), stones.end());

        // One iteration is one turn: smash the two heaviest stones.
        while (heap.size() > 1) {
            int y = heap.top();  // the heaviest stone (pop returns nothing, so read top first)
            heap.pop();
            int x = heap.top();  // the next heaviest, so x <= y
            heap.pop();
            // The lighter stone is destroyed and the heavier one goes back, y - x lighter.
            // When y == x both are destroyed: push nothing.
            if (y > x) heap.push(y - x);
        }

        // The last pair may have destroyed each other, leaving no stone at all.
        return heap.empty() ? 0 : heap.top();
    }
};
