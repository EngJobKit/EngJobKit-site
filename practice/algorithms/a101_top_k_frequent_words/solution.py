import heapq
from collections import Counter


class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        # Step 1: count each word in one pass (Counter is a dict of word -> count).
        counts = Counter(words)

        # Step 2: order the words the way the answer lists them: higher count first, and for
        # equal counts alphabetical order. Python compares tuples left to right, so the tuple
        # (-count, word) is smaller exactly when the word comes earlier in the answer: a larger
        # count makes -count smaller, and on a tie the words themselves are compared.
        heap = [(-count, word) for word, count in counts.items()]

        # Step 3: a min-heap of those tuples has the answer's first word at its root. heapify
        # arranges all m entries in O(m), cheaper than sorting them, and each pop then hands
        # over the next word in order for O(log m). Only k pops are needed.
        heapq.heapify(heap)
        return [heapq.heappop(heap)[1] for _ in range(k)]
