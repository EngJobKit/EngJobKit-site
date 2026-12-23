#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int leastInterval(vector<string>& tasks, int n) {
        // Only how many tasks each label has matters, so count them (26 labels at most).
        array<int, 26> counts{};
        for (const string& task : tasks) counts[task[0] - 'A']++;

        // The remaining counts of the labels ready to run; priority_queue is a max-heap.
        // Labels with equal counts are interchangeable, so the counts are all the heap needs.
        priority_queue<int> ready;
        for (int count : counts)
            if (count > 0) ready.push(count);

        // Labels cooling down, as (time they can run again, count left). Every cooldown has the
        // same length, so they become ready in the order they were added: a FIFO queue.
        queue<pair<int, int>> cooling;

        int time = 0;
        while (!ready.empty() || !cooling.empty()) {
            // Labels whose cooldown has ended compete with the ready ones again.
            while (!cooling.empty() && cooling.front().first <= time) {
                ready.push(cooling.front().second);
                cooling.pop();
            }

            if (!ready.empty()) {
                // Greedy: run the ready label with the most tasks left.
                int left = ready.top() - 1;
                ready.pop();
                if (left > 0) cooling.push({time + n + 1, left});  // runs again at time + n + 1
                time++;
            } else {
                // Nothing can run: idle until the first cooling label is ready, in one jump.
                time = cooling.front().first;
            }
        }
        return time;
    }
};
