#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<string> generateParenthesis(int n) {
        vector<string> out;
        string path;  // the string being built
        backtrack(n, 0, 0, path, out);
        return out;
    }

private:
    // Extend path, which holds `opened` '(' and `closed` ')', in every legal way.
    void backtrack(int n, int opened, int closed, string& path, vector<string>& out) {
        if ((int)path.size() == 2 * n) {
            out.push_back(path);  // both counts are n: a balanced string (push_back copies it)
            return;
        }
        // '(' is legal while fewer than n are written: the string can still be finished.
        if (opened < n) {
            path.push_back('(');                          // choose
            backtrack(n, opened + 1, closed, path, out);  // explore
            path.pop_back();                              // un-choose
        }
        // ')' is legal only while something is open: closed < opened, not closed < n.
        if (closed < opened) {
            path.push_back(')');
            backtrack(n, opened, closed + 1, path, out);
            path.pop_back();
        }
    }
};
