#include <bits/stdc++.h>
using namespace std;

class MyQueue {
    // New values go on top of inbox. outbox holds older values with the oldest on top.
    stack<int> inbox, outbox;

    // Pour only when outbox is empty: everything in inbox is newer than everything in outbox.
    // Pouring reverses the order, so inbox's oldest value ends up on top of outbox.
    void refill() {
        if (outbox.empty()) {
            while (!inbox.empty()) {
                outbox.push(inbox.top());
                inbox.pop();
            }
        }
    }

public:
    MyQueue() {}

    void push(int x) { inbox.push(x); }

    int pop() {
        refill();
        int front = outbox.top();
        outbox.pop();
        return front;
    }

    int peek() {
        refill();
        return outbox.top();
    }

    bool empty() { return inbox.empty() && outbox.empty(); }
};
