"""Tests for Determine if Two Strings Are Close. Expected outputs come from solution.py, checked
against brute(). Counting is O(n) and sorting the words O(n log n), which no time limit can tell
apart, so the large tests only reject searching through the reachable strings."""

import random
import string
from collections import Counter, deque

SHOWN = [
    {"name": "Example 1", "args": ("cab", "bca"), "expect": True},
    {"name": "Example 2", "args": ("aaab", "abbb"), "expect": True},
    {"name": "Example 3", "args": ("abc", "abd"), "expect": False},
    {"name": "Example 4", "args": ("aabbc", "abccc"), "expect": False},
]


def renamed_and_shuffled(n: int, seed: int) -> tuple[str, str]:
    """A random word of n letters and a copy with its letters renamed by a random permutation
    of the alphabet, then shuffled: close."""
    rng = random.Random(seed)
    letters = string.ascii_lowercase
    word1 = "".join(rng.choice(letters) for _ in range(n))
    names = dict(zip(letters, rng.sample(letters, 26), strict=True))
    word2 = [names[ch] for ch in word1]
    rng.shuffle(word2)
    return word1, "".join(word2)


def one_letter_changed(n: int, seed: int) -> tuple[str, str]:
    """Like renamed_and_shuffled, but one letter of word2 becomes another letter it already
    has: the letters still match, the counts don't."""
    word1, word2 = renamed_and_shuffled(n, seed)
    other = "a" if word2[-1] != "a" else "b"
    return word1, word2[:-1] + other


HIDDEN = [
    {"name": "one letter, the same", "args": ("a", "a"), "expect": True},
    {"name": "one letter, different", "args": ("a", "b"), "expect": False},
    {"name": "different lengths", "args": ("ab", "abb"), "expect": False},
    {"name": "a rearrangement", "args": ("abc", "cba"), "expect": True},
    {"name": "counts 2 and 1 renamed", "args": ("aab", "bba"), "expect": True},
    {"name": "a letter goes missing", "args": ("aab", "bbb"), "expect": False},
    {"name": "counts 3, 2, 1 renamed", "args": ("aaabbc", "abbbcc"), "expect": True},
    {"name": "same counts, different letters", "args": ("aabb", "ccdd"), "expect": False},
    {"name": "same letters, counts 3, 1 and 2, 2", "args": ("aaab", "aabb"), "expect": False},
    {
        "name": "same set of counts, different multiset",
        "args": ("abccdddeee", "abbccddeee"),
        "expect": False,
    },
    {"name": "one letter swapped for a new one", "args": ("abcde", "abcdd"), "expect": False},
    {
        "name": "the whole alphabet, reversed",
        "args": (string.ascii_lowercase, string.ascii_lowercase[::-1]),
        "expect": True,
    },
    {
        "name": "one letter repeated, a different letter",
        "args": ("z" * 50, "y" * 50),
        "expect": False,
    },
    {
        "name": "40,000 letters, close",
        "args": renamed_and_shuffled(40_000, 81),
        "expect": True,
        "limit_ms": 500,
    },
    {
        "name": "40,000 letters, one count off",
        "args": one_letter_changed(40_000, 82),
        "expect": False,
        "limit_ms": 500,
    },
]


def search(word1, word2):
    """Breadth-first search over sorted strings. Operation 1 can produce any order, so a state is
    the sorted string; operation 2 swaps two letters that occur. Every operation undoes itself,
    so the words are close exactly when sorted(word2) is reachable from sorted(word1)."""
    start, goal = "".join(sorted(word1)), "".join(sorted(word2))
    seen = {start}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        if state == goal:
            return True
        present = sorted(set(state))
        for i, a in enumerate(present):
            for b in present[i + 1 :]:
                renamed = state.translate(str.maketrans(a + b, b + a))
                nxt = "".join(sorted(renamed))
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
    return False


def brute(word1, word2):
    """The search when word1 has at most 6 distinct letters (at most 6! = 720 states);
    otherwise compare the letter sets and how many letters have each count."""
    if len(set(word1)) <= 6:
        return search(word1, word2)
    c1, c2 = Counter(word1), Counter(word2)
    return set(c1) == set(c2) and Counter(c1.values()) == Counter(c2.values())


def naive(word1, word2):
    """The approach the large tests must reject: search the reachable strings."""
    return search(word1, word2)


def random_cases(rng: random.Random):
    for _ in range(300):
        alphabet = rng.choice(("ab", "abc", "abcd"))
        word1 = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 8)))
        if rng.random() < 0.5:  # a renamed, shuffled copy, sometimes with one letter changed
            names = dict(zip("abcd", rng.sample("abcd", 4), strict=True))
            chars = [names[ch] for ch in word1]
            rng.shuffle(chars)
            if rng.random() < 0.4:
                chars[rng.randrange(len(chars))] = rng.choice("abcd")
            word2 = "".join(chars)
        else:
            word2 = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 8)))
        yield (word1, word2)
