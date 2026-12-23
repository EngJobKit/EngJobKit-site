"""Tests for Word Pattern. Expected outputs come from solution.py, checked against brute()."""

import random
import string

SHOWN = [
    {"name": "Example 1", "args": ("abba", "red blue blue red"), "expect": True},
    {"name": "Example 2", "args": ("abc", "up up down"), "expect": False},
    {"name": "Example 3", "args": ("aaa", "go go stop"), "expect": False},
    {"name": "Example 4", "args": ("ab", "hi there friend"), "expect": False},
]


def word_list(rng: random.Random, count: int) -> list[str]:
    """count different short words."""
    words: set[str] = set()
    while len(words) < count:
        words.add("".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(1, 3))))
    return sorted(words)


def follows(n: int, seed: int, letters: str = string.ascii_lowercase) -> tuple[str, str]:
    """A random pattern of n letters and the words it stands for, under a one-to-one pairing:
    comparing every pair of positions finds nothing to stop at."""
    rng = random.Random(seed)
    pattern = "".join(rng.choice(letters) for _ in range(n))
    meaning = dict(zip(letters, word_list(rng, len(letters)), strict=True))
    return pattern, " ".join(meaning[ch] for ch in pattern)


def two_letters_one_word_at_the_end(n: int, seed: int) -> tuple[str, str]:
    """Like follows(), over the letters a to x, then y and z both on one new word: the only bad
    pair of positions is the last two."""
    pattern, s = follows(n - 2, seed, string.ascii_lowercase[:24])
    return pattern + "yz", s + " zzzz zzzz"


HIDDEN = [
    {"name": "one letter, one word", "args": ("a", "word"), "expect": True},
    {"name": "one letter, two words", "args": ("a", "two words"), "expect": False},
    {"name": "two letters, one word", "args": ("ab", "same"), "expect": False},
    {"name": "one letter on two words", "args": ("aa", "hi bye"), "expect": False},
    {"name": "two letters on one word", "args": ("ab", "hi hi"), "expect": False},
    {"name": "two letters, two words", "args": ("ab", "hi bye"), "expect": True},
    {"name": "one letter repeated", "args": ("aaaa", "go go go go"), "expect": True},
    {"name": "words spelled like other letters", "args": ("abcd", "d c b a"), "expect": True},
    {"name": "a word is a prefix of another", "args": ("ab", "cat cats"), "expect": True},
    {
        "name": "the last word breaks rule 1",
        "args": ("abba", "red blue blue blue"),
        "expect": False,
    },
    {
        "name": "the last word breaks rule 2",
        "args": ("abcde", "one two three four one"),
        "expect": False,
    },
    {"name": "more letters than words", "args": ("abcabc", "a b c"), "expect": False},
    {"name": "10,000 words that follow", "args": follows(10_000, 76), "limit_ms": 500},
    {
        "name": "10,000 words, the last two break rule 2",
        "args": two_letters_one_word_at_the_end(10_000, 77),
        "limit_ms": 500,
    },
]


def brute(pattern, s):
    # Replace each letter and each word by the index of its first appearance: their shapes.
    words = s.split(" ")
    if len(words) != len(pattern):
        return False
    return [pattern.index(ch) for ch in pattern] == [words.index(w) for w in words]


def naive(pattern, s):
    """The O(n²) approach the large tests must reject: compare every pair of positions."""
    words = s.split(" ")
    if len(words) != len(pattern):
        return False
    n = len(words)
    for i in range(n):
        for j in range(i + 1, n):
            if (pattern[i] == pattern[j]) != (words[i] == words[j]):
                return False
    return True


def random_cases(rng: random.Random):
    vocabulary = ["a", "b", "ab", "ba", "cat", "dog"]
    for _ in range(300):
        n = rng.randint(1, 7)
        pattern = "".join(rng.choice("abc") for _ in range(n))
        kind = rng.random()
        if kind < 0.5:  # a one-to-one pairing, sometimes with one word changed
            meaning = dict(zip("abc", rng.sample(vocabulary, 3), strict=True))
            words = [meaning[ch] for ch in pattern]
            if rng.random() < 0.5:
                words[rng.randrange(n)] = rng.choice(vocabulary)
        elif kind < 0.8:  # random words, as many as letters
            words = [rng.choice(vocabulary) for _ in range(n)]
        else:  # random words, maybe a different number of them
            words = [rng.choice(vocabulary) for _ in range(rng.randint(1, 7))]
        yield (pattern, " ".join(words))
