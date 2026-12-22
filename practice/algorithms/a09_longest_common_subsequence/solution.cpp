#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        // dp[i][j] = the LCS length of the suffixes text1[i..] and text2[j..]:
        //   text1[i] == text2[j]  ->  1 + dp[i + 1][j + 1]   (match them, move both)
        //   otherwise             ->  max(dp[i + 1][j], dp[i][j + 1])   (drop one, try both)
        // An empty suffix shares nothing, so the extra last row and column are 0.
        //
        // Row i reads only row i + 1 and itself, so we fill rows from the bottom up and keep
        // just two of them: O(m * n) time, O(min(m, n)) space.
        if (text2.size() > text1.size()) {
            swap(text1, text2);  // the answer is symmetric; make the rows the short side
        }
        int m = text1.size(), n = text2.size();
        vector<int> below(n + 1, 0);  // row i + 1, starting with the all-zero empty-suffix row
        vector<int> row(n + 1, 0);  // row i; row[n] is never written: 0, the empty-suffix column
        for (int i = m - 1; i >= 0; i--) {
            for (int j = n - 1; j >= 0; j--) {
                if (text1[i] == text2[j]) {
                    row[j] = 1 + below[j + 1];  // diagonal: both suffixes lose their first letter
                } else {
                    // below: drop text1[i]; right: drop text2[j]
                    row[j] = max(below[j], row[j + 1]);
                }
            }
            // swap trades the two buffers in O(1), where `below = row` would copy every cell. The
            // old values left in row don't matter: the next pass overwrites them before reading.
            swap(below, row);
        }
        return below[0];  // dp[0][0]: the whole strings
    }
};
