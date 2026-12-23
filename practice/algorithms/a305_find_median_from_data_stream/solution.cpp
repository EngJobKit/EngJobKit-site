#include <bits/stdc++.h>
using namespace std;

class MedianFinder {
    // The smaller half of the numbers as a max-heap, and the larger half as a min-heap. Between
    // calls: every number in low <= every number in high, and low holds as many numbers as
    // high or one more. The median is then low's top, or the average of the two tops.
    priority_queue<int> low;
    priority_queue<int, vector<int>, greater<int>> high;

public:
    MedianFinder() {}

    void addNum(int num) {
        // Through low and on to high: the number that reaches high is low's largest, so the
        // order holds whichever half num belongs in.
        low.push(num);
        high.push(low.top());
        low.pop();
        // low may hold one extra number, never high.
        if (high.size() > low.size()) {
            low.push(high.top());
            high.pop();
        }
    }

    double findMedian() {
        if (low.size() > high.size()) return low.top();
        return (low.top() + high.top()) / 2.0;  // 2.0, not 2: integer division would round
    }
};
