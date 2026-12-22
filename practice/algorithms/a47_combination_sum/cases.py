"""Tests for Combination Sum. The answer is a list of combinations where neither order matters
("compare": "unordered_nested" in problem.json).

The time-limited tests defeat naive(), which tries every candidate at every step and throws away
the reorderings: [2, 3, 5, 7] fills 50 with 158 combinations but about 64 million sequences, and
even candidates with an odd target give it over 400 million dead ends."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ([3, 4, 5], 12),
        "expect": [[3, 3, 3, 3], [3, 4, 5], [4, 4, 4]],
    },
    {"name": "Example 2", "args": ([9, 2, 5], 9), "expect": [[9], [2, 2, 5]]},
    {"name": "Example 3", "args": ([6, 4], 7), "expect": []},
]

HIDDEN = [
    {"name": "one candidate, used once", "args": ([8], 8), "expect": [[8]]},
    {"name": "one candidate, used often", "args": ([7], 21), "expect": [[7, 7, 7]]},
    {"name": "one candidate that doesn't divide", "args": ([7], 20), "expect": []},
    {"name": "every candidate too big", "args": ([12, 30, 11], 10), "expect": []},
    {"name": "target 1", "args": ([3, 1, 2], 1), "expect": [[1]]},
    {
        "name": "a candidate of 1",
        "args": ([1, 4], 9),
        "expect": [[1] * 9, [1] * 5 + [4], [1, 4, 4]],
    },
    {"name": "a hundred 1s", "args": ([1], 100), "expect": [[1] * 100]},
    {"name": "decreasing candidates", "args": ([11, 8, 5, 3], 19)},
    {"name": "the largest candidate is the target", "args": ([10, 4, 25, 7], 25)},
    {"name": "only the two largest fit together", "args": ([40, 60, 99, 100], 100)},
    {"name": "many combinations", "args": ([5, 3, 1, 10, 8, 2, 7], 24)},
    {"name": "30 candidates, few small ones", "args": (list(range(12, 42)), 60)},
    {"name": "small candidates, target 50", "args": ([7, 3, 2, 5], 50), "limit_ms": 500},
    {"name": "even candidates, odd target", "args": ([8, 2, 6, 4], 61), "limit_ms": 500},
]


def brute(candidates, target):
    """The combinations for each total, from those of the smaller totals. A set of sorted
    tuples keeps one copy of each."""
    ways = [{()}] + [set() for _ in range(target)]
    for total in range(1, target + 1):
        for c in candidates:
            if c <= total:
                ways[total] |= {tuple(sorted((*w, c))) for w in ways[total - c]}
    return [list(w) for w in ways[target]]


def naive(candidates, target):
    """Try every candidate at every step, and keep one copy of each combination."""
    found = set()
    path = []

    def build(remaining):
        if remaining == 0:
            found.add(tuple(sorted(path)))
            return
        for c in candidates:
            if c <= remaining:
                path.append(c)
                build(remaining - c)
                path.pop()

    build(target)
    return [list(w) for w in found]


def random_cases(rng: random.Random):
    for _ in range(300):
        candidates = rng.sample(range(1, 13), rng.randint(1, 6))
        yield (candidates, rng.randint(1, 20))
