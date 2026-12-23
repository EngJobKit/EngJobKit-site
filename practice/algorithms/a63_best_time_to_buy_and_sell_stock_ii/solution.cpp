#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxProfit(vector<int>& prices) {
        // Any trade's profit is the sum of the daily changes it holds through, so the best total
        // is the sum of the positive daily changes: hold the share over every rise and no fall.
        // At most 10^5 / 2 rises of 10^4 each: 5 * 10^8, which fits in an int.
        int profit = 0;
        for (size_t day = 1; day < prices.size(); day++) {
            profit += max(0, prices[day] - prices[day - 1]);
        }
        return profit;
    }
};
