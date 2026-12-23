from collections import Counter


class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        m = len(p)
        # diff[c] = (count of c in the window) - (count of c in p). The window is an anagram of p
        # exactly when every diff is 0. The empty window starts out lacking all of p.
        diff: Counter[str] = Counter()
        for c in p:
            diff[c] -= 1
        off = len(diff)  # how many letters have a nonzero diff
        result = []
        for right, c in enumerate(s):
            # s[right] enters: diff[c] goes up by 1.
            if diff[c] == 0:
                off += 1  # c was balanced and won't be
            diff[c] += 1
            if diff[c] == 0:
                off -= 1  # c is balanced now
            if right >= m:
                # s[right - m] leaves, keeping the window at m letters: its diff goes down by 1.
                d = s[right - m]
                if diff[d] == 0:
                    off += 1
                diff[d] -= 1
                if diff[d] == 0:
                    off -= 1
            # Every count matches p's, which also means the window has exactly m letters.
            if off == 0:
                result.append(right - m + 1)
        return result
