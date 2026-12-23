#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minDistance(string word1, string word2) {
        // dp[i][j] = the fewest edits that turn word1[0..i) into word2[0..j). If the last letters
        // match, dp[i - 1][j - 1]; otherwise 1 + the cheapest of replace (dp[i - 1][j - 1]),
        // delete (dp[i - 1][j]) and insert (dp[i][j - 1]). Empty prefixes: dp[i][0] = i and
        // dp[0][j] = j. Two rows are enough, since row i reads only row i - 1 and itself.
        int m = word1.size(), n = word2.size();
        vector<int> prev(n + 1), cur(n + 1);
        iota(prev.begin(), prev.end(), 0);  // "" -> word2[0..j) takes j inserts
        for (int i = 1; i <= m; i++) {
            cur[0] = i;  // word1[0..i) -> "" takes i deletes
            for (int j = 1; j <= n; j++) {
                if (word1[i - 1] == word2[j - 1]) {
                    cur[j] = prev[j - 1];  // the letters already match
                } else {
                    cur[j] = 1 + min({prev[j - 1], prev[j], cur[j - 1]});  // replace, delete, insert
                }
            }
            swap(prev, cur);  // O(1); cur's old values are overwritten before they're read
        }
        return prev[n];
    }
};
