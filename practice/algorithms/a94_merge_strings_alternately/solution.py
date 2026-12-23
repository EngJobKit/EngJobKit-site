class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        # One index walks both words together. At each step take word1's letter, then word2's,
        # skipping a word once it has run out. The loop runs until the longer word is used up, so
        # its leftover letters come out one per step, in order.
        letters = []  # collect, then join once: += on a str can copy the whole string each time
        for i in range(max(len(word1), len(word2))):
            if i < len(word1):
                letters.append(word1[i])
            if i < len(word2):
                letters.append(word2[i])
        return "".join(letters)
