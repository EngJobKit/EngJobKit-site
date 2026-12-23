class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # Knuth-Morris-Pratt: scan haystack once, never moving back. j counts how many characters
        # of needle match the text ending at haystack[i].
        m = len(needle)
        lps = self.prefix_table(needle)
        j = 0
        for i, ch in enumerate(haystack):
            # Mismatch after a partial match: the text just matched is needle[:j], so the longest
            # shorter match still alive is its longest border, lps[j - 1]. Fall back until ch
            # extends a match, or nothing is left (j == 0).
            while j > 0 and ch != needle[j]:
                j = lps[j - 1]
            if ch == needle[j]:
                j += 1
            if j == m:
                return i - m + 1  # the match ends at i, so it starts m - 1 characters earlier
        return -1

    def prefix_table(self, needle: str) -> list[int]:
        # lps[k] is the length of the longest proper prefix of needle[: k + 1] that is also a
        # suffix of it (its longest "border"). Built with the same loop as the search, matching
        # needle against itself: `length` is the border of the prefix before k.
        lps = [0] * len(needle)
        length = 0
        for k in range(1, len(needle)):
            while length > 0 and needle[k] != needle[length]:
                length = lps[length - 1]  # try the next shorter border
            if needle[k] == needle[length]:
                length += 1  # needle[k] extends the border
            lps[k] = length
        return lps
