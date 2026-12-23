"""Tests for Implement Trie (Prefix Tree).

No test has a time limit. The plausible slow design keeps the words in a set and answers
startsWith by scanning them all. In Python that scan runs at C speed, about 30 ns a word, so the
largest input that fits in a test (about 2,000 words and 2,000 questions, 100 KB) takes it only
about 130 ms against the trie's 6 ms: too close to set a limit that rejects one and safely passes
the other, in Python and at a tenth of the limit in Java and C++. The large test checks
correctness at scale, and the explanation says the interviewer expects the trie."""

import random

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def word_of(rng, letters, low, high):
    return "".join(rng.choices(letters, k=rng.randint(low, high)))


def mixed_calls(n, seed, letters, longest):
    """n random calls. Two in five insert a word; the rest ask search or startsWith about an
    inserted word, a prefix of one, a longer version of one, or a random string."""
    rng = random.Random(seed)
    ops, words = [["Trie"]], []
    for _ in range(n):
        r = rng.random()
        if not words or r < 0.4:
            words.append(word_of(rng, letters, 1, longest))
            ops.append(["insert", words[-1]])
            continue
        word = rng.choice(words)
        if r < 0.55:
            s = word
        elif r < 0.7:
            s = word[: rng.randint(1, len(word))]
        elif r < 0.8:
            s = word + word_of(rng, letters, 1, 2)
        else:
            s = word_of(rng, letters, 1, longest)
        ops.append([rng.choice(("search", "startsWith")), s])
    return ops


def prefix_questions(seed, words, questions):
    """Inserts `words` distinct 4-letter words, then asks startsWith about 3-letter prefixes: one
    question in four about a word inserted near the end (which a scan in insertion order meets
    last), the rest about prefixes that no word has (which a scan checks against every word)."""
    rng = random.Random(seed)
    inserted: list[str] = []
    seen: set[str] = set()
    while len(inserted) < words:
        word = word_of(rng, LETTERS, 4, 4)
        if word not in seen:
            seen.add(word)
            inserted.append(word)
    prefixes = {w[:3] for w in inserted}
    ops = [["Trie"]] + [["insert", w] for w in inserted]
    for i in range(questions):
        if i % 4 == 0:
            prefix = rng.choice(inserted[-50:])[:3]
        else:
            prefix = word_of(rng, LETTERS, 3, 3)
            while prefix in prefixes:
                prefix = word_of(rng, LETTERS, 3, 3)
        ops.append(["startsWith", prefix])
    return ops


LONG = "q" * 1999 + "x"

SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["Trie"],
            ["insert", "card"],
            ["search", "car"],
            ["startsWith", "car"],
            ["insert", "car"],
            ["search", "car"],
            ["startsWith", "cart"],
        ],
        "expect": [None, None, False, True, None, True, False],
    },
    {
        "name": "Example 2",
        "ops": [
            ["Trie"],
            ["insert", "tea"],
            ["insert", "ten"],
            ["insert", "tea"],
            ["search", "te"],
            ["startsWith", "te"],
            ["search", "ten"],
            ["startsWith", "teas"],
        ],
        "expect": [None, None, None, None, False, True, True, False],
    },
    {
        "name": "Example 3",
        "ops": [
            ["Trie"],
            ["startsWith", "a"],
            ["insert", "a"],
            ["search", "a"],
            ["startsWith", "a"],
        ],
        "expect": [None, False, None, True, True],
    },
]

HIDDEN = [
    {
        "name": "nothing inserted",
        "ops": [["Trie"], ["search", "a"], ["startsWith", "z"], ["search", "abc"]],
        "expect": [None, False, False, False],
    },
    {
        "name": "a word is its own prefix",
        "ops": [
            ["Trie"],
            ["insert", "apple"],
            ["startsWith", "apple"],
            ["search", "apple"],
            ["search", "appl"],
            ["startsWith", "appl"],
            ["startsWith", "apples"],
        ],
        "expect": [None, None, True, True, False, True, False],
    },
    {
        "name": "the shorter word inserted after the longer",
        "ops": [
            ["Trie"],
            ["insert", "bandage"],
            ["search", "band"],
            ["startsWith", "band"],
            ["insert", "band"],
            ["search", "band"],
            ["search", "bandage"],
            ["search", "banda"],
        ],
        "expect": [None, None, False, True, None, True, True, False],
    },
    {
        "name": "the longer word inserted after the shorter",
        "ops": [
            ["Trie"],
            ["insert", "in"],
            ["search", "inn"],
            ["startsWith", "inn"],
            ["insert", "inn"],
            ["startsWith", "inn"],
            ["search", "in"],
            ["search", "i"],
        ],
        "expect": [None, None, False, False, None, True, True, False],
    },
    {
        "name": "the same word three times",
        "ops": [
            ["Trie"],
            ["insert", "echo"],
            ["insert", "echo"],
            ["insert", "echo"],
            ["search", "echo"],
            ["startsWith", "ech"],
            ["search", "ech"],
        ],
        "expect": [None, None, None, None, True, True, False],
    },
    {
        "name": "words that part near the end",
        "ops": [
            ["Trie"],
            ["insert", "interview"],
            ["insert", "internet"],
            ["insert", "interval"],
            ["search", "inter"],
            ["startsWith", "inter"],
            ["startsWith", "interv"],
            ["search", "internal"],
            ["startsWith", "interne"],
            ["search", "intervals"],
            ["search", "interval"],
        ],
        "expect": [None, None, None, None, False, True, True, False, True, False, True],
    },
    {
        "name": "letters at both ends of the alphabet",
        "ops": [
            ["Trie"],
            ["insert", "a"],
            ["insert", "zzzzz"],
            ["insert", "az"],
            ["search", "z"],
            ["startsWith", "zzz"],
            ["search", "az"],
            ["search", "za"],
            ["startsWith", "b"],
            ["startsWith", "y"],
        ],
        "expect": [None, None, None, None, False, True, True, False, False, False],
    },
    {"name": "questions between the inserts, two letters", "ops": mixed_calls(60, 3, "ab", 5)},
    {
        "name": "a 2,000-letter word",
        "ops": [
            ["Trie"],
            ["insert", LONG],
            ["search", LONG[:-1]],
            ["startsWith", LONG[:-1]],
            ["startsWith", "q" * 2000],
            ["search", LONG],
            ["insert", "q" * 2000],
            ["search", "q" * 2000],
        ],
        "expect": [None, None, False, True, False, True, None, True],
    },
    {"name": "1,000 random calls", "ops": mixed_calls(1000, 4, "abc", 8)},
    {"name": "500 random calls, all letters", "ops": mixed_calls(500, 5, LETTERS, 6)},
    {"name": "1,500 words, then 1,500 prefix questions", "ops": prefix_questions(6, 1500, 1500)},
]


def random_cases(rng: random.Random):
    for _ in range(200):
        letters = rng.choice(("ab", "abc", "xyz"))
        yield mixed_calls(rng.randint(1, 30), rng.random(), letters, rng.randint(1, 5))


class Brute:
    """The words in a list, scanned on every question."""

    def __init__(self):
        self.words = []

    def insert(self, word):
        self.words.append(word)

    def search(self, word):
        return word in self.words

    def startsWith(self, prefix):
        return any(w.startswith(prefix) for w in self.words)
