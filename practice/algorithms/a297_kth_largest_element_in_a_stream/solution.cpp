#include <bits/stdc++.h>
using namespace std;

class KthLargest {
    // A min-heap of the k largest values seen so far: its smallest, top(), is the k-th largest.
    int k;
    priority_queue<int, vector<int>, greater<int>> heap;

public:
    KthLargest(int k, vector<int>& nums) : k(k) {
        for (int x : nums) add(x);
    }

    int add(int val) {
        if ((int)heap.size() < k) {
            heap.push(val);
        } else if (val > heap.top()) {
            // val joins the k largest, and the smallest of them drops out.
            heap.pop();
            heap.push(val);
        }
        // Otherwise val is too small to be among the k largest, and nothing changes.
        return heap.top();
    }
};
