#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isMatch(string s, string p) {
        int m = s.size(), n = p.size();

        // matches[i][j] = does the rest of the string, s[i..], match the rest of the pattern,
        // p[j..]? Both can be empty, hence the extra row and column. Each cell reads only cells
        // below it or to its right, so fill from the bottom-right corner. Bottom-up also avoids
        // recursion, which would go up to m + n calls deep.
        // char rather than bool: vector<bool> packs bits, which makes every access slower.
        vector<vector<char>> matches(m + 1, vector<char>(n + 1, false));
        matches[m][n] = true;  // an empty pattern matches only the empty string

        // Row m (nothing left of s) is filled too: x*y* can still match the empty rest.
        for (int i = m; i >= 0; i--) {
            for (int j = n - 1; j >= 0; j--) {
                // Does the pattern element p[j] match the character s[i]? There must be one.
                bool first = i < m && (p[j] == '.' || p[j] == s[i]);
                if (j + 1 < n && p[j + 1] == '*') {
                    // Zero copies: skip "p[j]*". One more copy: use p[j] on s[i] and stay at j,
                    // so the star can take more.
                    matches[i][j] = matches[i][j + 2] || (first && matches[i + 1][j]);
                } else {
                    // A plain letter or '.': it must match s[i], then the rests must match.
                    matches[i][j] = first && matches[i + 1][j + 1];
                }
            }
        }
        return matches[0][0];
    }
};
