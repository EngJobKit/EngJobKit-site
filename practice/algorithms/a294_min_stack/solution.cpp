#include <bits/stdc++.h>
using namespace std;

class MinStack {
    // Each entry is {value, smallest value at or below it}. Only the top of a stack changes, so
    // an entry's stored minimum stays right for as long as the entry is in the stack.
    vector<pair<int, int>> stack;  // back() is the top

public:
    MinStack() {}

    void push(int val) {
        // The new minimum: val, or the minimum below it, which the current top already holds.
        int low = stack.empty() ? val : min(val, stack.back().second);
        stack.push_back({val, low});
    }

    void pop() {
        // The entries below never included this one in their minimums: nothing to recompute.
        stack.pop_back();
    }

    int top() { return stack.back().first; }

    int getMin() { return stack.back().second; }
};
