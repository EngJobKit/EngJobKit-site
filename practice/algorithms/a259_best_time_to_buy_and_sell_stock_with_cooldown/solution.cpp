#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxProfit(vector<int>& prices) {
        // The best profit so far in each of the three states at the end of a day:
        //   hold: you own a share
        //   sold: you sold today, so tomorrow is a cooldown day
        //   rest: you own nothing and are free to buy tomorrow
        // Before day 0, hold and sold are impossible. UNREACHABLE stands for minus infinity: far
        // below any real profit, yet adding a price to it can't overflow, as it would from
        // INT_MIN (signed overflow is undefined behaviour).
        const int UNREACHABLE = INT_MIN / 2;
        int hold = UNREACHABLE, sold = UNREACHABLE, rest = 0;

        for (int p : prices) {
            // Every new value must come from yesterday's values, so compute all three before
            // overwriting any of them.
            int newHold = max(hold, rest - p);  // keep holding, or buy (never right after a sale)
            int newSold = hold + p;             // sell the share held yesterday
            int newRest = max(rest, sold);      // keep resting, or finish a cooldown
            hold = newHold;
            sold = newSold;
            rest = newRest;
        }

        // Ending with a share is never best, so the answer owns nothing.
        return max(sold, rest);
    }
};
