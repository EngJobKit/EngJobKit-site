import java.util.*;

class Solution {
    public int longestCommonSubsequence(String text1, String text2) {
        // dp[i][j] = the LCS length of the suffixes text1[i..] and text2[j..]:
        //   text1[i] == text2[j]  ->  1 + dp[i + 1][j + 1]   (match them, move both)
        //   otherwise             ->  max(dp[i + 1][j], dp[i][j + 1])   (drop one, try both)
        // An empty suffix shares nothing, so the extra last row and column are 0.
        //
        // Row i reads only row i + 1 and itself, so we fill rows from the bottom up and keep
        // just two of them: O(m * n) time, O(min(m, n)) space.
        if (text2.length() > text1.length()) {
            // The answer is symmetric; make the rows the short side.
            return longestCommonSubsequence(text2, text1);
        }
        int n = text2.length();
        int[] below = new int[n + 1]; // row i + 1, starting with the all-zero empty-suffix row
        for (int i = text1.length() - 1; i >= 0; i--) {
            // Row i, in a fresh array: `row = below` would only copy the reference, and writing
            // row[j] would then overwrite cells of the row below that are still needed.
            int[] row = new int[n + 1]; // row[n] = 0 is the empty-suffix column
            for (int j = n - 1; j >= 0; j--) {
                if (text1.charAt(i) == text2.charAt(j)) {
                    row[j] = 1 + below[j + 1]; // diagonal: both suffixes lose their first letter
                } else {
                    // below: drop text1[i]; right: drop text2[j]
                    row[j] = Math.max(below[j], row[j + 1]);
                }
            }
            below = row;
        }
        return below[0]; // dp[0][0]: the whole strings
    }
}
