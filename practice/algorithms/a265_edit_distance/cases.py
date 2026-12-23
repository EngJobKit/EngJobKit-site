"""Tests for Edit Distance. Expected outputs come from solution.py, checked against brute().

The time-limited tests are 300 x 300 letters, like Longest Common Subsequence's: the plain
recursion branches three ways on every mismatch and never finishes, while a memoized top-down
solution (90,000 states, at most 600 calls deep) stays well inside the limit."""

import random
from collections import deque

SHOWN = [
    {"name": "Example 1", "args": ("cart", "march"), "expect": 3},
    {"name": "Example 2", "args": ("abc", ""), "expect": 3},
    {"name": "Example 3", "args": ("stone", "tones"), "expect": 2},
]


def random_text(seed: int, n: int, letters: str) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(letters) for _ in range(n))


LONG = random_text(72, 500, "abcdefghijklmnopqrstuvwxyz")

HIDDEN = [
    {"name": "both empty", "args": ("", ""), "expect": 0},
    {"name": "build from nothing", "args": ("", "xyz"), "expect": 3},
    {"name": "already equal", "args": ("same", "same"), "expect": 0},
    {"name": "one letter replaced", "args": ("cat", "cut"), "expect": 1},
    {"name": "insert at the front", "args": ("bc", "abc"), "expect": 1},
    {"name": "delete in the middle", "args": ("abxc", "abc"), "expect": 1},
    {"name": "nothing in common", "args": ("abc", "xyz"), "expect": 3},
    {"name": "reversed", "args": ("abcd", "dcba")},
    {"name": "rotated by one", "args": ("abcde", "bcdea"), "expect": 2},
    {"name": "500 letters to nothing", "args": (LONG, ""), "expect": 500},
    {"name": "500 equal letters", "args": (LONG, LONG), "expect": 0},
    # Plain recursion branches three ways on every mismatch: these never finish without a memo.
    {
        "name": "300 x 300 random letters",
        "args": (random_text(65, 300, "abcd"), random_text(650, 300, "abcd")),
        "limit_ms": 500,
    },
    {
        "name": "300 x 300, nothing in common",
        "args": ("ab" * 150, "cd" * 150),
        "expect": 300,
        "limit_ms": 500,
    },
]


def brute(word1, word2):
    """Breadth-first search over strings, one edit per step (small inputs only). An optimal
    sequence never needs a letter that is in neither word, nor a string longer than the longer
    word (do the deletes first and the inserts last), so the search stays inside those."""
    if word1 == word2:
        return 0
    if not word1 or not word2:
        return len(word1) + len(word2)  # only inserts, or only deletes
    letters = sorted(set(word1 + word2))
    longest = max(len(word1), len(word2))
    seen = {word1}
    queue = deque([(word1, 0)])
    while queue:
        word, steps = queue.popleft()
        nexts = [word[:k] + word[k + 1 :] for k in range(len(word))]  # deletes
        for k in range(len(word)):  # replaces
            nexts += [word[:k] + ch + word[k + 1 :] for ch in letters if ch != word[k]]
        if len(word) < longest:  # inserts
            for k in range(len(word) + 1):
                nexts += [word[:k] + ch + word[k:] for ch in letters]
        for nxt in nexts:
            if nxt == word2:
                return steps + 1
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, steps + 1))
    raise AssertionError("unreachable: word2 is always reachable")


def naive(word1, word2):
    """The plain recursion without a memo: three branches on every mismatch."""

    def dist(i, j):
        if i == len(word1):
            return len(word2) - j  # insert the rest of word2
        if j == len(word2):
            return len(word1) - i  # delete the rest of word1
        if word1[i] == word2[j]:
            return dist(i + 1, j + 1)
        return 1 + min(dist(i + 1, j + 1), dist(i + 1, j), dist(i, j + 1))

    return dist(0, 0)


def random_cases(rng: random.Random):
    for _ in range(300):
        yield (
            "".join(rng.choice("abc") for _ in range(rng.randint(0, 5))),
            "".join(rng.choice("abc") for _ in range(rng.randint(0, 5))),
        )
