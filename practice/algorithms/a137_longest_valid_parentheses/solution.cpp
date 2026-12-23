#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestValidParentheses(string s) {
        // A stack of indices, as in Valid Parentheses. At the bottom is a "wall": the index of the
        // last ')' that had no partner (-1 at the start), which no valid substring can cross.
        // Above it, the indices of the '(' still waiting for their ')'.
        vector<int> stack = {-1};
        int best = 0;
        for (int i = 0; i < (int)s.size(); i++) {
            if (s[i] == '(') {
                stack.push_back(i);
            } else {
                stack.pop_back();  // match this ')' with the '(' on top, or remove the wall
                if (stack.empty()) {
                    stack.push_back(i);  // nothing was open: this ')' is the new wall
                } else {
                    // Everything after the new top, up to i, is matched.
                    best = max(best, i - stack.back());
                }
            }
        }
        return best;
    }
};
