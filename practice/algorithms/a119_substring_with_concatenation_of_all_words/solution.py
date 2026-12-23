from collections import Counter


class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        w, k = len(words[0]), len(words)
        need = Counter(words)  # how many copies of each word a match contains
        result = []
        # A match starting at i is cut at i, i + w, i + 2w, ... Starts with the same remainder
        # mod w share those cuts, so each offset is one sliding window over a sequence of words.
        for offset in range(w):
            have: Counter[str] = Counter()  # the words in the window s[left:right + w]
            count = 0  # how many words the window holds
            left = offset
            for right in range(offset, len(s) - w + 1, w):
                word = s[right : right + w]
                if word not in need:
                    # No match can contain this piece: empty the window and restart after it.
                    have.clear()
                    count = 0
                    left = right + w
                    continue
                have[word] += 1
                count += 1
                # One copy too many: drop words from the left until this word fits again. No
                # start before the new left can match, since its window holds all those copies.
                while have[word] > need[word]:
                    have[s[left : left + w]] -= 1
                    count -= 1
                    left += w
                # k words, none above its need: since both totals are k, every count is exact.
                if count == k:
                    result.append(left)
                    # Drop the first word so the window can move on (matches may overlap).
                    have[s[left : left + w]] -= 1
                    count -= 1
                    left += w
        return result
