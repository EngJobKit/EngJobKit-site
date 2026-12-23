class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        # The answer is a prefix of every string, so it is strs[0][:j] for some j. Find j by
        # reading the strings column by column: column j belongs to the prefix only if every
        # string has a character at j and they are all the same.
        first = strs[0]
        for j, ch in enumerate(first):
            for word in strs:  # (first matches itself; comparing it costs one step)
                # Two ways the prefix ends: this word has run out (check that first, so we never
                # read past its end), or it has a different character here.
                if j == len(word) or word[j] != ch:
                    return first[:j]
        # Every column of strs[0] matched in every string: all of strs[0] is the prefix.
        return first
