import java.util.*;

class Solution {
    public int minDistance(String word1, String word2) {
        // dp[i][j] = the fewest edits that turn word1[0..i) into word2[0..j). If the last letters
        // match, dp[i - 1][j - 1]; otherwise 1 + the cheapest of replace (dp[i - 1][j - 1]),
        // delete (dp[i - 1][j]) and insert (dp[i][j - 1]). Empty prefixes: dp[i][0] = i and
        // dp[0][j] = j. Two rows are enough, since row i reads only row i - 1 and itself.
        int m = word1.length(), n = word2.length();
        int[] prev = new int[n + 1];
        for (int j = 0; j <= n; j++) {
            prev[j] = j; // "" -> word2[0..j) takes j inserts
        }
        for (int i = 1; i <= m; i++) {
            int[] cur = new int[n + 1];
            cur[0] = i; // word1[0..i) -> "" takes i deletes
            for (int j = 1; j <= n; j++) {
                if (word1.charAt(i - 1) == word2.charAt(j - 1)) {
                    cur[j] = prev[j - 1]; // the letters already match
                } else {
                    // replace, delete or insert
                    cur[j] = 1 + Math.min(prev[j - 1], Math.min(prev[j], cur[j - 1]));
                }
            }
            prev = cur;
        }
        return prev[n];
    }
}
