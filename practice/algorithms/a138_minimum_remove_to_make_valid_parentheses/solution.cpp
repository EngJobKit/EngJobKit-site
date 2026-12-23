#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string minRemoveToMakeValid(string s) {
        // Match parentheses as in Valid Parentheses, but keep the indices of the open '(' on a
        // stack. Only two kinds of parenthesis are removed: a ')' that arrives when nothing is
        // open, and a '(' that is still open when the string ends.
        int n = s.size();
        vector<bool> drop(n, false);
        vector<int> openAt;  // indices of the '(' not matched yet
        for (int i = 0; i < n; i++) {
            if (s[i] == '(') {
                openAt.push_back(i);
            } else if (s[i] == ')') {
                if (openAt.empty()) drop[i] = true;  // nothing to close: can never be matched
                else openAt.pop_back();              // closes the most recent open '('
            }
        }
        for (int i : openAt) drop[i] = true;  // these '(' were never closed
        // Build the answer once. s.erase() for each removal would shift everything after it:
        // O(n) per removal.
        string out;
        out.reserve(n);
        for (int i = 0; i < n; i++) {
            if (!drop[i]) out += s[i];
        }
        return out;
    }
};
