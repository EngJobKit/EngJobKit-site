from collections import Counter


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        if m > len(s2):
            return False  # no substring of s2 is long enough
        # need[c]: how many more c's the window needs to match s1. Positive = still missing,
        # 0 = exactly enough, negative = too many (a letter s1 lacks goes negative at once).
        need = Counter(s1)
        # The total of the positive need values: how many of s1's letters the window lacks.
        missing = m
        for right, c in enumerate(s2):
            # s2[right] enters the window.
            if need[c] > 0:
                missing -= 1  # a letter we still needed, not a spare
            need[c] -= 1
            # Keep the window at m letters: once it is longer, s2[right - m] leaves.
            if right >= m:
                d = s2[right - m]
                need[d] += 1
                if need[d] > 0:
                    missing += 1  # it was needed: the window is now short of d
            # m letters that include all m of s1's letters have room for nothing else, so the
            # window is a permutation of s1.
            if missing == 0:
                return True
        return False
