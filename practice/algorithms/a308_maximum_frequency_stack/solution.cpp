#include <bits/stdc++.h>
using namespace std;

class FreqStack {
    unordered_map<int, int> freq;  // val -> how many copies of it are in the stack right now
    // groups[f - 1] is a stack of the values that have reached frequency f, in the order they
    // got there. A value with 3 copies is in the first three groups, once per copy.
    vector<vector<int>> groups;

public:
    FreqStack() {}

    void push(int val) {
        int f = ++freq[val];
        if (f > (int)groups.size()) groups.emplace_back();  // a new highest frequency
        groups[f - 1].push_back(val);
    }

    int pop() {
        // The top group holds the most frequent values, and its back is the one that reached
        // that frequency last: the one closest to the top of the stack.
        vector<int>& top = groups.back();
        int val = top.back();
        top.pop_back();
        freq[val]--;
        // When the top group empties, the next group down becomes the top: it holds val.
        if (top.empty()) groups.pop_back();
        return val;
    }
};
