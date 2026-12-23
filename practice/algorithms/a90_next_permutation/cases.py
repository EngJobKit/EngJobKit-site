"""Tests for Next Permutation. The method rearranges nums in place and returns nothing; the test
reads nums after the call ("check": "arg0" in problem.json). Expected lists come from
solution.py, checked against brute(), which walks the permutations in sorted order.

brute() is also the slow approach the time-limited tests reject: on 100 values whose next
permutation is far along the sorted order, walking there would take longer than the age of the
universe. Every test without a limit keeps brute() fast: at most 9 values, or a next permutation
that comes within the first few steps."""

import itertools
import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 4, 3, 1],), "expect": [3, 1, 2, 4]},
    {"name": "Example 2", "args": ([5, 4, 2, 1],), "expect": [1, 2, 4, 5]},
    {"name": "Example 3", "args": ([1, 3, 3, 2],), "expect": [2, 1, 3, 3]},
]

HIDDEN = [
    {"name": "one value", "args": ([7],), "expect": [7]},
    {"name": "two, increasing", "args": ([1, 2],), "expect": [2, 1]},
    {"name": "two, decreasing", "args": ([2, 1],), "expect": [1, 2]},
    {"name": "all equal", "args": ([4, 4, 4],), "expect": [4, 4, 4]},
    {"name": "increasing: swap the last two", "args": ([1, 2, 3, 4, 5, 6],)},
    {
        "name": "pivot in the middle",
        "args": ([1, 5, 8, 4, 7, 6, 5, 3, 1],),
        "expect": [1, 5, 8, 5, 1, 3, 4, 6, 7],
    },
    {
        # >= in the pivot scan: equal neighbours belong to the suffix.
        "name": "equal values after the pivot",
        "args": ([1, 5, 5],),
        "expect": [5, 1, 5],
    },
    {
        # The rightmost 5 must be the one swapped, or the suffix is left out of order.
        "name": "the larger value appears twice",
        "args": ([4, 5, 5, 3],),
        "expect": [5, 3, 4, 5],
    },
    {"name": "zeros", "args": ([0, 0, 1, 0],), "expect": [0, 1, 0, 0]},
    {"name": "last of its kind: wraps round", "args": ([3, 3, 2, 1, 1, 0],)},
    {"name": "100 increasing values", "args": (list(range(100)),)},
    {
        "name": "100 values, one step before the last",
        "args": (list(range(100, 2, -1)) + [1, 2],),
        "limit_ms": 500,
    },
    {
        "name": "100 random values with repeats",
        "args": ([rng.randint(0, 20) for rng in [random.Random(90)] for _ in range(100)],),
        "limit_ms": 500,
    },
]


def brute(nums):
    """Permutations of a sorted list come out in lexicographic order (repeats included, when
    values repeat): the first one larger than nums is the next permutation. If none is larger,
    nums was the last, and the answer wraps round to the first."""
    target = tuple(nums)
    for perm in itertools.permutations(sorted(nums)):
        if perm > target:
            return list(perm)
    return sorted(nums)


def random_cases(rng: random.Random):
    for _ in range(200):
        high = rng.choice((1, 2, 3, 9))
        yield ([rng.randint(0, high) for _ in range(rng.randint(1, 7))],)
