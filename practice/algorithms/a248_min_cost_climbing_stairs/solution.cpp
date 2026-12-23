#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minCostClimbingStairs(vector<int>& cost) {
        // reach(i) = the least total fee paid to arrive on stair i (its own fee not paid yet).
        // Beginning on stair 0 or 1 is free: reach(0) = reach(1) = 0.
        // The last move onto stair i came from stair i - 1 or i - 2, after paying that stair:
        //   reach(i) = min(reach(i - 1) + cost[i - 1], reach(i - 2) + cost[i - 2])
        // The top is "stair" n = cost.size(), so the answer is reach(n).
        // Each value needs only the two before it, so two variables replace the table.
        int twoBack = 0, oneBack = 0;  // reach(i - 2) and reach(i - 1)
        for (size_t i = 2; i <= cost.size(); i++) {
            int here = min(oneBack + cost[i - 1], twoBack + cost[i - 2]);
            twoBack = oneBack;
            oneBack = here;
        }
        return oneBack;  // reach(n): the top
    }
};
