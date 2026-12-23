#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<string>> partition(string s) {
        int n = s.size();
        // pal[i][j]: s[i..j], both ends included, is a palindrome. Its ends must match and its
        // inside (row i + 1) must be one too, so the rows are filled from the bottom up.
        pal.assign(n, vector<bool>(n, false));
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i; j < n; j++) {
                pal[i][j] = s[i] == s[j] && (j - i < 2 || pal[i + 1][j - 1]);
            }
        }
        out.clear();
        path.clear();
        backtrack(s, 0);
        return out;
    }

private:
    vector<vector<bool>> pal;
    vector<vector<string>> out;
    vector<string> path;  // the pieces chosen so far, left to right

    // Cut s from `start` on into palindromes in every way, after the pieces in `path`.
    void backtrack(const string& s, int start) {
        int n = s.size();
        if (start == n) {
            out.push_back(path);  // the whole string is cut; push_back stores a copy
            return;
        }
        for (int end = start; end < n; end++) {
            if (!pal[start][end]) continue;  // only a palindrome can be the next piece
            path.push_back(s.substr(start, end - start + 1));  // choose: substr takes a length
            backtrack(s, end + 1);  // explore: the rest of the string
            path.pop_back();        // un-choose
        }
    }
};
