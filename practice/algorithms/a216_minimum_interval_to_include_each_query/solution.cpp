#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> minInterval(vector<vector<int>>& intervals, vector<int>& queries) {
        // Sweep the intervals by left end while answering the queries from smallest to largest.
        vector<vector<int>> byLeft = intervals;
        sort(byLeft.begin(), byLeft.end());
        // The positions of the queries, in increasing order of value, so each answer can go
        // back where its query was.
        vector<int> order(queries.size());
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return queries[a] < queries[b]; });

        vector<int> answers(queries.size(), -1);
        // The intervals that have started, smallest size first, as {size, right}. Some may have
        // ended already; they're dropped when they reach the top.
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> started;
        size_t i = 0;
        for (int j : order) {
            int q = queries[j];
            while (i < byLeft.size() && byLeft[i][0] <= q) {
                started.push({byLeft[i][1] - byLeft[i][0] + 1, byLeft[i][1]});
                i++;
            }
            // Ended before q means ended before every later query too: drop it for good.
            while (!started.empty() && started.top().second < q) started.pop();
            if (!started.empty()) answers[j] = started.top().first;
        }
        return answers;
    }
};
