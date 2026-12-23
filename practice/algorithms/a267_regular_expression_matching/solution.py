class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)

        # matches[i][j] = does the rest of the string, s[i:], match the rest of the pattern,
        # p[j:]? Both can be empty, so the table has an extra row and column. Each cell reads
        # only cells below it or to its right, so we fill from the bottom-right corner.
        matches = [[False] * (n + 1) for _ in range(m + 1)]
        matches[m][n] = True  # an empty pattern matches only the empty string

        # Row m (nothing left of s) is filled too: x*y* can still match the empty rest.
        # Cells where p[j] is itself a '*' get False and are never read: every move skips
        # over the star together with the element before it.
        for i in range(m, -1, -1):
            for j in range(n - 1, -1, -1):
                # Does the pattern element p[j] match the character s[i]? There must be one.
                first = i < m and p[j] in (s[i], ".")
                if j + 1 < n and p[j + 1] == "*":
                    # p[j] with a star. Two ways to go on, and either may succeed:
                    #   zero copies: skip "p[j]*" entirely and match s[i:] against p[j + 2:]
                    #   one more copy: use p[j] on s[i], then stay at j so the star can take
                    #                  more copies, or stop at the next step by skipping
                    matches[i][j] = matches[i][j + 2] or (first and matches[i + 1][j])
                else:
                    # A plain letter or '.': it must match s[i], then the rests must match.
                    matches[i][j] = first and matches[i + 1][j + 1]

        return matches[0][0]
