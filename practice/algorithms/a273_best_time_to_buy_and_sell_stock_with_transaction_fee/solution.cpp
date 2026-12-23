#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) {
        // The best profit so far in each state at the end of a day (money spent counts as
        // negative): hold = holding one share, cash = holding nothing. Day 0: bought, or not.
        // The answer is at most a fee-free trade on every rise, about 1.25 * 10^9 at the limits,
        // so int is enough.
        int hold = -prices[0], cash = 0;

        for (int p : prices) {
            hold = max(hold, cash - p);  // keep holding, or buy today
            cash = max(cash, hold + p - fee);  // keep the cash, or sell today and pay the fee
        }
        return cash;  // holding a share at the end is never better
    }
};
