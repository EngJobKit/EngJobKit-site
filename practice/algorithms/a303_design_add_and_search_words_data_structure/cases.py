"""Tests for Design Add and Search Words Data Structure.

The time-limited test adds 2,400 distinct 5-letter words, then makes 2,400 searches with two
dots each, after two fixed letters. Naive keeps the words in sets by length and, for a
search with a dot, tests every word of that length against the search turned into a regular
expression: about 6 million fullmatch() calls. The trie follows the fixed letters and branches
only at the dots, where few children are left."""

import random
import re
from collections import defaultdict

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def word_of(rng, letters, low, high):
    return "".join(rng.choices(letters, k=rng.randint(low, high)))


def with_dots(rng, word, dots):
    """word with `dots` of its letters (at random places) replaced by '.'."""
    chars = list(word)
    for i in rng.sample(range(len(chars)), min(dots, len(chars))):
        chars[i] = "."
    return "".join(chars)


def mixed_calls(n, seed, letters, longest):
    """n random calls. Two in five add a word; the rest search for an added word, a shorter or
    longer version of one, or a random string, each with up to two letters turned into dots."""
    rng = random.Random(seed)
    ops, words = [["WordDictionary"]], []
    for _ in range(n):
        r = rng.random()
        if not words or r < 0.4:
            words.append(word_of(rng, letters, 1, longest))
            ops.append(["addWord", words[-1]])
            continue
        word = rng.choice(words)
        if r < 0.7:
            s = word
        elif r < 0.8:
            s = word[:-1] or word + rng.choice(letters)
        elif r < 0.85:
            s = word + rng.choice(letters)
        else:
            s = word_of(rng, letters, 1, longest)
        ops.append(["search", with_dots(rng, s, rng.randint(0, 2))])
    return ops


def dotted_searches(seed, words, searches):
    """`words` distinct 5-letter words, then `searches` searches with two dots among the last
    three places. One search in three matches a word added near the end, which a scan in insertion
    order meets last; the others keep a word's first letters and match nothing."""
    rng = random.Random(seed)
    added: list[str] = []
    seen: set[str] = set()
    while len(added) < words:
        word = word_of(rng, LETTERS, 5, 5)
        if word not in seen:
            seen.add(word)
            added.append(word)
    ops = [["WordDictionary"]] + [["addWord", w] for w in added]
    for i in range(searches):
        if i % 3 == 0:
            word = rng.choice(added[-50:])
        else:
            word = rng.choice(added)[:2] + word_of(rng, LETTERS, 3, 3)
        dots = rng.sample(range(2, 5), 2)
        ops.append(["search", "".join("." if j in dots else c for j, c in enumerate(word))])
    return ops


SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["WordDictionary"],
            ["addWord", "rope"],
            ["addWord", "ripe"],
            ["addWord", "rip"],
            ["search", "rip"],
            ["search", "r.pe"],
            ["search", "ro."],
            ["search", ".i."],
        ],
        "expect": [None, None, None, None, True, True, False, True],
    },
    {
        "name": "Example 2",
        "ops": [
            ["WordDictionary"],
            ["search", "a"],
            ["addWord", "at"],
            ["search", "."],
            ["search", ".t"],
            ["search", ".."],
            ["search", "at."],
        ],
        "expect": [None, False, None, False, True, True, False],
    },
]

HIDDEN = [
    {
        "name": "no words added",
        "ops": [["WordDictionary"], ["search", "."], ["search", "ab"], ["search", "a.."]],
        "expect": [None, False, False, False],
    },
    {
        "name": "only the last branch matches",
        "ops": [
            ["WordDictionary"],
            ["addWord", "bax"],
            ["addWord", "bbx"],
            ["addWord", "bcy"],
            ["search", "b.y"],
            ["search", "..y"],
            ["search", ".bz"],
            ["search", "b.x"],
        ],
        "expect": [None, None, None, None, True, True, False, True],
    },
    {
        "name": "a dot can't stand for a missing letter",
        "ops": [
            ["WordDictionary"],
            ["addWord", "cats"],
            ["search", "ca."],
            ["search", "ca.."],
            ["search", "cat.."],
            ["search", ".ats"],
        ],
        "expect": [None, None, False, True, False, True],
    },
    {
        "name": "a word that begins another",
        "ops": [
            ["WordDictionary"],
            ["addWord", "bandage"],
            ["search", "band"],
            ["search", "ba.d"],
            ["addWord", "band"],
            ["search", "ba.d"],
            ["search", "band..."],
            ["search", "band.."],
        ],
        "expect": [None, None, False, False, None, True, True, False],
    },
    {
        "name": "two dots side by side",
        "ops": [
            ["WordDictionary"],
            ["addWord", "moon"],
            ["addWord", "mean"],
            ["search", "m..n"],
            ["search", "..on"],
            ["search", "mo.."],
            ["search", "..an"],
            ["search", "..in"],
        ],
        "expect": [None, None, None, True, True, True, True, False],
    },
    {
        "name": "no dots, and the same word twice",
        "ops": [
            ["WordDictionary"],
            ["addWord", "echo"],
            ["addWord", "echo"],
            ["search", "echo"],
            ["search", "ech"],
            ["search", "echoe"],
            ["search", "ech."],
        ],
        "expect": [None, None, None, True, False, False, True],
    },
    {
        "name": "letters at both ends of the alphabet",
        "ops": [
            ["WordDictionary"],
            ["addWord", "a"],
            ["addWord", "zz"],
            ["search", "."],
            ["search", "z."],
            ["search", ".a"],
            ["search", "z"],
        ],
        "expect": [None, None, None, True, True, False, False],
    },
    {
        "name": "25-letter words",
        "ops": [
            ["WordDictionary"],
            ["addWord", "x" * 24 + "y"],
            ["addWord", "x" * 25],
            ["search", "x" * 23 + ".y"],
            ["search", "." + "x" * 23 + "z"],
            ["search", "x" * 12 + "." + "x" * 11 + "."],
            ["search", "x" * 24],
        ],
        "expect": [None, None, None, True, False, True, False],
    },
    {"name": "searches between the adds, two letters", "ops": mixed_calls(80, 3, "ab", 5)},
    {"name": "1,000 random calls", "ops": mixed_calls(1000, 4, "abc", 7)},
    {"name": "800 random calls, all letters", "ops": mixed_calls(800, 5, LETTERS, 6)},
    {
        "name": "2,400 words, then 2,400 searches with dots",
        "ops": dotted_searches(6, 2400, 2400),
        "limit_ms": 150,
    },
]


def random_cases(rng: random.Random):
    for _ in range(200):
        letters = rng.choice(("ab", "abc", "xyz"))
        yield mixed_calls(rng.randint(1, 30), rng.random(), letters, rng.randint(1, 5))


class Brute:
    """The words in a list; a search compares itself with each word letter by letter."""

    def __init__(self):
        self.words = []

    def addWord(self, word):
        self.words.append(word)

    def search(self, word):
        return any(
            len(w) == len(word) and all(p in (".", c) for p, c in zip(word, w, strict=True))
            for w in self.words
        )


class Naive:
    """The words in sets by length. A search without dots is one set lookup; a search with dots
    is a regular expression ('.' already means any character) tested against every word of the
    same length."""

    def __init__(self):
        self.by_length = defaultdict(set)

    def addWord(self, word):
        self.by_length[len(word)].add(word)

    def search(self, word):
        words = self.by_length[len(word)]
        if "." not in word:
            return word in words
        pattern = re.compile(word)
        return any(pattern.fullmatch(w) for w in words)
