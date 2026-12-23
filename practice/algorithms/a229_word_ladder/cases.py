"""Tests for Word Ladder. Expected outputs come from solution.py, checked against brute(), which
compares every pair of words to build the graph and then runs a plain BFS.

The time-limited tests use all 7,776 five-letter words over the letters a to f, a dense graph in
which almost every word is reachable. They defeat naive() below: a BFS that finds each word's
neighbors by comparing it with every word not yet reached. That is O(N²) comparisons, several
seconds here, while generating neighbors from patterns takes a few milliseconds. A BFS that tries
all 26 letters in every position (O(N · 26 · L²)) passes comfortably."""

import itertools
import random
from collections import deque


def cube(letters, length, seed):
    """Every word of the given length over the given letters, shuffled."""
    words = ["".join(t) for t in itertools.product(letters, repeat=length)]
    random.Random(seed).shuffle(words)
    return words


def long_ladder(steps):
    """Start from "aaaaa"; step i moves the letter at position i % 5 one place up the alphabet.
    A position changes again only five steps later, and its letter only ever increases, so two
    words more than one step apart differ in at least two positions: the only ladder from the
    first word to the last is the whole chain."""
    word = list("aaaaa")
    out = ["aaaaa"]
    for i in range(steps):
        word[i % 5] = chr(ord(word[i % 5]) + 1)
        out.append("".join(word))
    return out


LADDER = long_ladder(120)
LADDER_LIST = LADDER[1:]
random.Random(5).shuffle(LADDER_LIST)

SHOWN = [
    {
        "name": "Example 1",
        "args": ("cold", "warm", ["cord", "card", "ward", "warm", "worm", "word", "corm"]),
        "expect": 5,
    },
    {
        "name": "Example 2",
        "args": ("ape", "man", ["apt", "opt", "oat", "mat", "man", "map"]),
        "expect": 6,
    },
    {"name": "Example 3", "args": ("lead", "gold", ["load", "goad", "lend"]), "expect": 0},
    {"name": "Example 4", "args": ("cat", "dog", ["bat", "bag", "dog", "fog"]), "expect": 0},
]

HIDDEN = [
    {"name": "one change away", "args": ("hit", "hot", ["hot"]), "expect": 2},
    {"name": "only endWord listed, two changes away", "args": ("hit", "hog", ["hog"]), "expect": 0},
    {"name": "one-letter words", "args": ("a", "c", ["b", "c", "d"]), "expect": 2},
    {
        "name": "beginWord is in the list too",
        "args": ("lime", "lake", ["lime", "like", "lake", "line"]),
        "expect": 3,
    },
    {
        "name": "the step that looks closer to endWord is a dead end",
        "args": ("mist", "gold", ["mold", "most", "gist", "gild", "gilt", "gold"]),
        "expect": 5,
    },
    {
        "name": "several shortest ladders",
        "args": ("aaa", "bbb", ["aab", "aba", "baa", "abb", "bab", "bba", "bbb"]),
        "expect": 4,
    },
    {
        "name": "two letters to change, but only a detour gets there",
        "args": ("abc", "ayz", ["xbc", "xyc", "xyz", "ayz"]),
        "expect": 5,
    },
    {
        "name": "two separate groups of words",
        "args": ("ant", "elk", ["art", "arm", "ark", "elk", "ilk", "inn"]),
        "expect": 0,
    },
    {
        "name": "a ladder of 121 words",
        "args": (LADDER[0], LADDER[-1], LADDER_LIST),
        "expect": 121,
    },
    {
        "name": "7,776 words, endWord as far away as possible",
        "args": ("aaaaa", "fffff", cube("abcdef", 5, 1)),
        "expect": 6,
        "limit_ms": 1000,
    },
    {
        "name": "7,777 words, endWord unreachable",
        "args": ("aaaaa", "zzzzz", cube("abcdef", 5, 2) + ["zzzzz"]),
        "expect": 0,
        "limit_ms": 1000,
    },
]


def differ_by_one(a, b):
    return sum(x != y for x, y in zip(a, b, strict=True)) == 1


def brute(beginWord, endWord, wordList):
    """Join every pair of words that differ in one letter, then BFS from beginWord."""
    if endWord not in wordList:
        return 0
    words = [beginWord] + [w for w in wordList if w != beginWord]
    neighbors = {w: [x for x in words if differ_by_one(w, x)] for w in words}
    dist = {beginWord: 1}
    queue = deque([beginWord])
    while queue:
        w = queue.popleft()
        for x in neighbors[w]:
            if x not in dist:
                dist[x] = dist[w] + 1
                queue.append(x)
    return dist.get(endWord, 0)


def naive(beginWord, endWord, wordList):
    """BFS that finds each word's neighbors by comparing it with every word not reached yet
    (with a C-speed letter comparison). Correct, but O(N²) comparisons."""
    left = set(wordList)
    if endWord not in left:
        return 0
    left.discard(beginWord)
    queue = deque([(beginWord, 1)])
    while queue:
        word, length = queue.popleft()
        for other in list(left):
            if sum(map(str.__ne__, word, other)) == 1:
                if other == endWord:
                    return length + 1
                left.remove(other)
                queue.append((other, length + 1))
    return 0


def random_cases(rng: random.Random):
    for _ in range(250):
        length = rng.randint(1, 4)
        letters = "abcd"[: rng.randint(2, 4)]
        possible = ["".join(t) for t in itertools.product(letters, repeat=length)]
        if len(possible) < 3:
            continue
        begin, end = rng.sample(possible, 2)
        others = [w for w in possible if w not in (begin, end)]
        words = rng.sample(others, rng.randint(0, min(10, len(others))))
        if rng.random() < 0.85:
            words.append(end)
        if rng.random() < 0.2:
            words.append(begin)
        rng.shuffle(words)
        if words:
            yield (begin, end, words)
