#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findMaximizedCapital(int k, int w, vector<int>& profits, vector<int>& capital) {
        // Sorted by capital requirement, the affordable projects are always a prefix, and the
        // prefix only grows because capital never goes down. Pairs keep each profit with its
        // own requirement; sort compares pairs by the first field, then the second.
        int n = profits.size();
        vector<pair<int, int>> projects(n);  // (capital, profit)
        for (int i = 0; i < n; i++) projects[i] = {capital[i], profits[i]};
        sort(projects.begin(), projects.end());
        int unlocked = 0;  // projects[0..unlocked-1] have been pushed onto the heap

        // Profits of the projects we can afford and haven't done; priority_queue is a max-heap.
        priority_queue<int> affordable;

        for (int step = 0; step < k; step++) {
            // Every project finished so far may have unlocked more: push their profits.
            while (unlocked < n && projects[unlocked].first <= w) {
                affordable.push(projects[unlocked].second);
                unlocked++;
            }
            // Nothing affordable now means nothing ever: capital only grows by doing projects.
            if (affordable.empty()) break;

            // Greedy: the most profitable affordable project. The problem promises the answer
            // fits in an int.
            w += affordable.top();
            affordable.pop();
        }
        return w;
    }
};
