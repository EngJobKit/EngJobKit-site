class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # dp[i][j] = the number of ways to spell t[:j] with letters of s[:i]. For the last
        # letter of s[:i], s[i - 1], either
        #   skip it:                 dp[i - 1][j], or
        #   use it as t's j-th letter (only if s[i - 1] == t[j - 1]): dp[i - 1][j - 1].
        # Spelling the empty t[:0] has exactly one way (pick nothing), whatever the prefix of s.
        #
        # Row i reads only row i - 1, so keep a single row, ways[j] = dp[i][j]. Go through j
        # DOWNWARDS: then ways[j - 1] still holds the previous row's value when ways[j] reads
        # it, so the current letter of s is used at most once in each way. Going upwards would
        # let one "a" of s fill several positions of t.
        n = len(t)
        ways = [1] + [0] * n  # row 0: only the empty prefix of t can be spelt from nothing
        for ch in s:
            for j in range(n, 0, -1):
                if t[j - 1] == ch:
                    ways[j] += ways[j - 1]  # the ways that use this letter as t[j - 1]
        # Python's integers don't overflow. Counts for prefixes of t can grow far past 64 bits
        # even when the final answer is small; see the Java and C++ versions.
        return ways[n]
