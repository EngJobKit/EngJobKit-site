class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        if m + n != len(s3):
            return False  # every letter of s3 comes from exactly one of the two strings

        # dp[i][j] = can s1[:i] and s2[:j] be interleaved into s3[:i + j]? The last letter of
        # s3[:i + j] is s3[i + j - 1], and it came from one of the two strings:
        #   from s1 (step down):  dp[i - 1][j] and s1[i - 1] == s3[i + j - 1]
        #   from s2 (step right): dp[i][j - 1] and s2[j - 1] == s3[i + j - 1]
        # Both can be possible at once, so it's an "or": no guessing which string to take.
        #
        # Row i reads only row i - 1 (above) and itself (left), so one row is enough: when
        # row[j] is about to be updated it still holds dp[i - 1][j], and row[j - 1] already
        # holds dp[i][j - 1]. That's the follow-up's O(len(s2)) memory.
        row = [False] * (n + 1)
        row[0] = True  # two empty prefixes make the empty prefix of s3
        for j in range(1, n + 1):  # row 0: s3 must start with s2[:j]
            row[j] = row[j - 1] and s2[j - 1] == s3[j - 1]

        for i in range(1, m + 1):
            row[0] = row[0] and s1[i - 1] == s3[i - 1]  # column 0: s3 must start with s1[:i]
            for j in range(1, n + 1):
                letter = s3[i + j - 1]
                row[j] = (row[j] and s1[i - 1] == letter) or (row[j - 1] and s2[j - 1] == letter)

        return row[n]  # dp[m][n]: all of s1 and all of s2 make all of s3
