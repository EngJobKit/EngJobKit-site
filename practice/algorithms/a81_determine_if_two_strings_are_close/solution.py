from collections import Counter


class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        # A shortcut: no operation changes the length.
        if len(word1) != len(word2):
            return False

        # Each word's letter counts. Operation 1 only reorders, so these are all that matter.
        counts1 = Counter(word1)
        counts2 = Counter(word2)

        # Invariant 1: the set of letters that occur. Operation 2 only swaps letters that are
        # both present, so no letter can appear or disappear.
        if counts1.keys() != counts2.keys():  # key views compare like sets
            return False

        # Invariant 2: the counts, ignoring which letter has which. Operation 2 hands the counts
        # around between letters but never changes them. Sorting at most 26 numbers is O(1).
        # If both invariants match, renaming letters can give each letter word2's count.
        return sorted(counts1.values()) == sorted(counts2.values())
