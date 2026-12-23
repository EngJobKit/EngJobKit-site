#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxProfit(vector<int>& prices) {
        // One state per step of "buy, sell, buy, sell": the best profit so far (cash spent counts
        // as negative) for someone who has finished that step by today. The holding states start
        // at a value no real plan can reach (the lowest profit after a buy is -10^5); INT_MIN / 2
        // leaves room to add a price without overflowing.
        int buy1 = INT_MIN / 2, buy2 = INT_MIN / 2;
        int sell1 = 0, sell2 = 0;

        for (int p : prices) {
            // Keep yesterday's value, or take today's trade from the previous step. Reading the
            // predecessor's value from today means buying and selling on the same day, which adds
            // 0, so plans with fewer trades show up in sell2 too.
            buy1 = max(buy1, -p);
            sell1 = max(sell1, buy1 + p);
            buy2 = max(buy2, sell1 - p);
            sell2 = max(sell2, buy2 + p);
        }
        return sell2;  // >= sell1 >= 0: two trades, one, or none
    }
};
