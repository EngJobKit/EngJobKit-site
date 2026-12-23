"""Tests for Unique Number of Occurrences. Expected outputs come from solution.py, checked against
brute(). With at most 1,000 elements even an O(n²) solution is fast, so no test has a time limit:
the large ones check correctness only."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([4, 4, 4, 9, 9, 2],), "expect": True},
    {"name": "Example 2", "args": ([5, 7, 7, 5],), "expect": False},
    {"name": "Example 3", "args": ([1, 2, 3],), "expect": False},
]


def staircase(counts: list[int], seed: int) -> list[int]:
    """A different random value for each count, repeated that many times, shuffled."""
    rng = random.Random(seed)
    values = rng.sample(range(-1000, 1001), len(counts))
    arr = [v for v, c in zip(values, counts, strict=True) for _ in range(c)]
    rng.shuffle(arr)
    return arr


HIDDEN = [
    {"name": "one element", "args": ([8],), "expect": True},
    {"name": "two equal values", "args": ([2, 2],), "expect": True},
    {"name": "two different values", "args": ([1, 2],), "expect": False},
    {"name": "all equal", "args": ([0, 0, 0, 0],), "expect": True},
    {"name": "negative values", "args": ([-1, -1, -2],), "expect": True},
    {"name": "counts 3, 2 and 1, shuffled", "args": ([3, 1, 3, 2, 3, 2],), "expect": True},
    {"name": "two of three counts equal", "args": ([1, 1, 2, 2, 2, 3, 3],), "expect": False},
    {"name": "the extreme values", "args": ([-1000, 1000, 1000],), "expect": True},
    {"name": "a count equal to a value", "args": ([2, 2, 1, 3, 3, 3],), "expect": True},
    {
        "name": "990 elements, counts 1 to 44",
        "args": (staircase(list(range(1, 45)), 80),),
        "expect": True,
    },
    {
        "name": "989 elements, counts 1 to 43 and 43 again",
        "args": (staircase([*range(1, 44), 43], 81),),
        "expect": False,
    },
    {
        "name": "1,000 distinct values",
        "args": (random.Random(82).sample(range(-1000, 1001), 1000),),
        "expect": False,
    },
]


def brute(arr):
    """Count each distinct value by scanning, then compare every pair of counts."""
    values = sorted(set(arr))
    counts = [arr.count(v) for v in values]
    for i in range(len(counts)):
        for j in range(i + 1, len(counts)):
            if counts[i] == counts[j]:
                return False
    return True


def random_cases(rng: random.Random):
    for _ in range(300):
        pool = rng.sample(range(-5, 6), rng.randint(1, 4))
        yield ([rng.choice(pool) for _ in range(rng.randint(1, 12))],)
