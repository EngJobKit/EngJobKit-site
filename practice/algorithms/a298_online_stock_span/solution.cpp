#include <bits/stdc++.h>
using namespace std;

class StockSpanner {
    // {price, span} for the days that could still stop a later span. Their prices strictly fall
    // from bottom to top: a day at or below a later day's price is folded into that day's span.
    vector<pair<int, int>> stack;  // back() is the top

public:
    StockSpanner() {}

    int next(int price) {
        int span = 1;  // today itself
        // Each day at or below today's price is in today's span, with all the days it absorbed.
        while (!stack.empty() && stack.back().first <= price) {
            span += stack.back().second;
            stack.pop_back();
        }
        stack.push_back({price, span});
        return span;
    }
};
