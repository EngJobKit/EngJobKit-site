#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isInterleave(string s1, string s2, string s3) {
        int m = s1.size(), n = s2.size();
        if (m + n != (int) s3.size()) {
            return false;  // every letter of s3 comes from exactly one of the two strings
        }

        // dp[i][j] = can s1[0..i) and s2[0..j) be interleaved into s3[0..i + j)? Its last letter,
        // s3[i + j - 1], came from s1 (dp[i - 1][j], a step down) or from s2 (dp[i][j - 1], a step
        // right). One row is enough: before row[j] is updated it still holds dp[i - 1][j], and
        // row[j - 1] already holds dp[i][j - 1].
        vector<char> row(n + 1, false);  // vector<char> rather than vector<bool>'s packed bits
        row[0] = true;  // two empty prefixes make the empty prefix of s3
        for (int j = 1; j <= n; j++) {  // row 0: s3 must start with s2[0..j)
            row[j] = row[j - 1] && s2[j - 1] == s3[j - 1];
        }

        for (int i = 1; i <= m; i++) {
            row[0] = row[0] && s1[i - 1] == s3[i - 1];  // column 0: only s1
            for (int j = 1; j <= n; j++) {
                char letter = s3[i + j - 1];
                // Both ways can be possible at once, so it's an "or", not a choice.
                row[j] = (row[j] && s1[i - 1] == letter) || (row[j - 1] && s2[j - 1] == letter);
            }
        }
        return row[n];  // all of s1 and all of s2 make all of s3
    }
};
