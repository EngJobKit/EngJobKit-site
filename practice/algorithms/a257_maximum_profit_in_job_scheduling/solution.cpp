#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int jobScheduling(vector<int>& startTime, vector<int>& endTime, vector<int>& profit) {
        int n = startTime.size();
        // Sort the jobs by end time. Then the jobs that a job can follow (those that end by the
        // time it starts) are always a prefix of the sorted order.
        vector<array<int, 3>> jobs(n);  // {end, start, profit}: sorting compares the end first
        for (int i = 0; i < n; i++) {
            jobs[i] = {endTime[i], startTime[i], profit[i]};
        }
        sort(jobs.begin(), jobs.end());
        vector<int> ends(n);
        for (int i = 0; i < n; i++) {
            ends[i] = jobs[i][0];
        }

        // best[i] = the most profit from the first i jobs in this order (best[0] = 0). The i-th
        // job is either skipped (best[i - 1]) or taken: its profit plus best[k], where the first
        // k jobs are the ones that end by its start. The total is at most 5 * 10^4 * 10^4 =
        // 5 * 10^8, so int is enough.
        vector<int> best(n + 1, 0);
        for (int i = 0; i < n; i++) {
            auto [end, start, gain] = jobs[i];
            // upper_bound finds the first end > start, so k counts the ends <= start: a job that
            // ends exactly when this one starts is allowed. lower_bound would wrongly drop it.
            int k = upper_bound(ends.begin(), ends.end(), start) - ends.begin();
            best[i + 1] = max(best[i], gain + best[k]);
        }
        return best[n];
    }
};
