#include <bits/stdc++.h>
using namespace std;

class RecentCounter {
    // The times of the requests still inside the window, oldest at the front.
    queue<int> times;

public:
    RecentCounter() {}

    int ping(int t) {
        times.push(t);
        // Times only grow, so a request older than t - 3000 is out of every later window too.
        while (times.front() < t - 3000) times.pop();
        return times.size();
    }
};
