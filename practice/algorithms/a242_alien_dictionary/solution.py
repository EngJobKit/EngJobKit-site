from collections import deque
from itertools import pairwise


class Solution:
    def alienOrder(self, words: list[str]) -> str:
        # One node per letter that appears anywhere, even a letter no comparison mentions: it
        # still belongs in the answer. after[a] holds the letters that must come after a, the
        # arrows a -> b of the graph. A set ignores a fact that several pairs repeat.
        after: dict[str, set[str]] = {ch: set() for word in words for ch in word}

        # Neighbouring words are enough: if every neighbouring pair is in order, so is the list.
        for first, second in pairwise(words):
            # strict=False: stop at the end of the shorter word.
            for a, b in zip(first, second, strict=False):
                if a != b:
                    # The first difference decides which word comes first, so it is the only
                    # fact this pair gives. The letters after it say nothing.
                    after[a].add(b)
                    break
            else:
                # No difference within the shorter length: one word is a prefix of the other.
                # The shorter one comes first in every alphabet, so a word followed by its own
                # proper prefix can't be sorted at all.
                if len(first) > len(second):
                    return ""

        # Kahn's algorithm. missing[ch] counts the letters that must come before ch and haven't
        # been placed yet. A letter with none can go next.
        missing = dict.fromkeys(after, 0)
        for a in after:
            for b in after[a]:
                missing[b] += 1
        ready = deque(ch for ch, count in missing.items() if count == 0)
        order = []
        while ready:
            ch = ready.popleft()
            order.append(ch)
            # sorted() only makes the output the same on every run (a set's order can change
            # between runs); any order of these letters is correct.
            for b in sorted(after[ch]):
                missing[b] -= 1
                if missing[b] == 0:
                    ready.append(b)

        # A letter on a cycle always waits for another letter on it, so it is never placed.
        return "".join(order) if len(order) == len(after) else ""
