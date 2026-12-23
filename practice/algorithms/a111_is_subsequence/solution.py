class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # Greedy: match each character of s with its FIRST possible copy in t. An earlier match
        # never leaves less of t for the rest of s, so no other way of matching can do better.
        i = j = 0  # i: the next character of s to find; j: the next character of t to read
        while i < len(s) and j < len(t):
            if s[i] == t[j]:
                i += 1  # found s[i]: look for the next one from here on
            j += 1  # t[j] is used or skipped; either way it is never looked at again
        # True when every character of s was found (an empty s needs nothing from t).
        return i == len(s)
