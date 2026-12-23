from collections import defaultdict


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        if endWord not in wordList:
            return 0  # every word after beginWord must be listed, endWord included
        n = len(beginWord)

        # Two words differ in exactly one letter when they match the same pattern with a "*" in
        # that position: "cold" and "cord" both match "co*d". So file every word under each of
        # its n patterns; a word's neighbors are then the other words in its n buckets.
        by_pattern: defaultdict[str, list[str]] = defaultdict(list)
        for word in wordList:
            for i in range(n):
                by_pattern[word[:i] + "*" + word[i + 1 :]].append(word)

        # Breadth-first search by levels: level k holds the words whose shortest ladder from
        # beginWord has k words. Each word is marked seen when it is first found, so it joins
        # only the first (lowest) level that reaches it.
        seen = {beginWord}
        level = [beginWord]
        length = 1
        while level:
            length += 1  # the words found now are one step further away
            next_level = []
            for word in level:
                for i in range(n):
                    # pop: once a bucket has been expanded, all its words are seen, so it never
                    # needs scanning again. Each bucket is scanned at most once in total.
                    for nxt in by_pattern.pop(word[:i] + "*" + word[i + 1 :], []):
                        if nxt == endWord:
                            return length
                        if nxt not in seen:
                            seen.add(nxt)
                            next_level.append(nxt)
            level = next_level
        return 0  # the levels ran out before reaching endWord: no ladder
