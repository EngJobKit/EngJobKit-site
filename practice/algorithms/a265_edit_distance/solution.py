class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # dp[i][j] = the fewest edits that turn word1[:i] into word2[:j]. Look at the last
        # letters, a = word1[i - 1] and b = word2[j - 1]:
        #   a == b: keep it, no edit:          dp[i - 1][j - 1]
        #   else 1 + the cheapest of
        #     replace a with b:                dp[i - 1][j - 1]
        #     delete a:                        dp[i - 1][j]
        #     insert b at the end:             dp[i][j - 1]
        # An empty prefix needs one insert or delete per letter: dp[i][0] = i, dp[0][j] = j.
        #
        # Row i reads only row i - 1 and itself, so keep two rows: O(m * n) time and O(n) space.
        m, n = len(word1), len(word2)
        prev = list(range(n + 1))  # row 0: "" -> word2[:j] takes j inserts
        for i in range(1, m + 1):
            cur = [i] + [0] * n  # cur[0]: word1[:i] -> "" takes i deletes
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    cur[j] = prev[j - 1]  # the letters already match
                else:
                    cur[j] = 1 + min(
                        prev[j - 1],  # replace word1[i - 1] with word2[j - 1]
                        prev[j],  # delete word1[i - 1]
                        cur[j - 1],  # insert word2[j - 1]
                    )
            prev = cur
        return prev[n]  # dp[m][n]: all of word1 into all of word2
