"""Tests for Replace Words.

The time-limited tests defeat naive(), which tests every root against every word: thousands of
words times thousands of roots is about 40 million startswith() calls. Most of the words match no
root, so stopping at the first match doesn't help."""

import random

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def random_words(rng, count, length, letters=LETTERS):
    return ["".join(rng.choices(letters, k=length)) for _ in range(count)]


def many_roots(seed, roots, words):
    """Distinct 5-letter roots, and 7-letter words of which one in twenty is a root with letters
    added."""
    rng = random.Random(seed)
    dictionary = sorted(set(random_words(rng, roots, 5)))
    rng.shuffle(dictionary)
    sentence = random_words(rng, words, 7)
    for i in range(0, words, 20):
        sentence[i] = rng.choice(dictionary) + "ing"
    return dictionary, " ".join(sentence)


def shared_beginnings(seed, roots, words):
    """Roots and words that all start with the same letters, so a comparison can't stop at the
    first one."""
    rng = random.Random(seed)
    dictionary = sorted({"in" + w for w in random_words(rng, roots, 4)})
    rng.shuffle(dictionary)
    sentence = ["in" + w for w in random_words(rng, words, 5)]
    sentence[-1] = dictionary[-1] + "s"
    return dictionary, " ".join(sentence)


SHOWN = [
    {
        "name": "Example 1",
        "args": (["under", "un", "re"], "undertake the rerun unless it rains"),
        "expect": "un the re un it rains",
    },
    {
        "name": "Example 2",
        "args": (["pen"], "open the pencil case"),
        "expect": "open the pen case",
    },
    {
        "name": "Example 3",
        "args": (["sunny", "sunlight"], "sun sunny sunnier"),
        "expect": "sun sunny sunnier",
    },
]

HIDDEN = [
    {"name": "one word, one root", "args": (["ha"], "happy"), "expect": "ha"},
    {"name": "one word, no root fits", "args": (["ho"], "happy"), "expect": "happy"},
    {"name": "the word is a root", "args": (["tea", "team"], "team tea"), "expect": "tea tea"},
    {"name": "the word is shorter than the root", "args": (["water"], "wat w"), "expect": "wat w"},
    {
        "name": "one root inside another, long one first",
        "args": (["abcd", "abc", "ab"], "abcde abx acd"),
        "expect": "ab ab acd",
    },
    {
        "name": "one root inside another, short one first",
        "args": (["ab", "abc", "abcd"], "abcde abx acd"),
        "expect": "ab ab acd",
    },
    {
        "name": "a one-letter root",
        "args": (["a", "apple"], "apple banana a"),
        "expect": "a banana a",
    },
    {"name": "the root appears later in the word", "args": (["port"], "report portal airport")},
    {
        "name": "every word is replaced",
        "args": (["s"], "she sells sea shells"),
        "expect": "s s s s",
    },
    {
        "name": "repeated roots and words",
        "args": (["to", "to"], "tomato tomato to"),
        "expect": "to to to",
    },
    {
        "name": "a branch that nearly matches",
        "args": (["carpet", "carton", "cat"], "carpenter cartoon cats carpets"),
        "expect": "carpenter cartoon cat carpet",
    },
    {"name": "long root, long word", "args": (["x" * 99 + "y"], "x" * 300 + " " + "x" * 99 + "yz")},
    {"name": "6,000 roots, 7,000 words", "args": many_roots(49, 6000, 7000), "limit_ms": 500},
    {
        "name": "roots that share a beginning",
        "args": shared_beginnings(50, 6000, 7000),
        "limit_ms": 500,
    },
]


def brute(dictionary, sentence):
    """The shortest of all the roots each word starts with."""
    return " ".join(
        min((root for root in dictionary if word.startswith(root)), key=len, default=word)
        for word in sentence.split(" ")
    )


def naive(dictionary, sentence):
    """The same, a little smarter: roots sorted by length, stopping at the first that fits."""
    roots = sorted(dictionary, key=len)
    words = sentence.split(" ")
    for i, word in enumerate(words):
        for root in roots:
            if word.startswith(root):
                words[i] = root
                break
    return " ".join(words)


def random_cases(rng: random.Random):
    for _ in range(400):
        letters = rng.choice(("ab", "abc"))
        dictionary = [
            "".join(rng.choices(letters, k=rng.randint(1, 5))) for _ in range(rng.randint(1, 6))
        ]
        words = [
            "".join(rng.choices(letters, k=rng.randint(1, 7))) for _ in range(rng.randint(1, 6))
        ]
        yield (dictionary, " ".join(words))
