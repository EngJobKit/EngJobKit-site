class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n = len(s)
        # pal[i][j]: s[i..j], both ends included, is a palindrome. Its ends must match and its
        # inside must be a palindrome too (an inside of 0 or 1 letters always is). The inside is
        # row i + 1, so the rows are filled from the bottom up.
        pal = [[False] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                pal[i][j] = s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1])

        out: list[list[str]] = []
        path: list[str] = []  # the pieces chosen so far, left to right

        def backtrack(start: int) -> None:
            """Cut s[start:] into palindromes in every way, after the pieces in path."""
            if start == n:
                out.append(path[:])  # the whole string is cut: record a copy
                return
            for end in range(start, n):
                # Only a palindrome can be the next piece. A prefix that isn't one is never
                # extended, so its whole subtree is skipped.
                if pal[start][end]:
                    path.append(s[start : end + 1])  # choose: end is included
                    backtrack(end + 1)  # explore: the rest of the string
                    path.pop()  # un-choose

        backtrack(0)
        return out
