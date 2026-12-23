"""Tests for Remove Duplicates from Sorted Array II. The method compacts nums in place, so the
test reads nums afterwards ("check": "arg0" in problem.json). Only its first k elements count, so
checker.py recomputes them from the arguments.

No time limit: deleting extra copies with `del nums[i]` is O(n²), but the shifting runs in C and
finishes inside any limit at sizes these tests can hold, so the large inputs check correctness
only."""

import random


def runs(seed: int, count: int, longest: int) -> list[int]:
    """`count` increasing values, each repeated 1 to `longest` times."""
    rng = random.Random(seed)
    out, value = [], -2000
    for _ in range(count):
        value += rng.randint(1, 3)
        out += [value] * rng.randint(1, longest)
    return out


SHOWN = [
    {"name": "Example 1", "args": ([2, 2, 2, 3],), "expect": [2, 2, 3, 3]},
    {
        "name": "Example 2",
        "args": ([0, 0, 1, 1, 1, 1, 5, 6, 6, 6],),
        "expect": [0, 0, 1, 1, 5, 6, 6, 6, 6, 6],
    },
    {"name": "Example 3", "args": ([-1, 0, 0, 3],), "expect": [-1, 0, 0, 3]},
]

HIDDEN = [
    {"name": "one element", "args": ([5],)},
    {"name": "two equal", "args": ([4, 4],)},
    {"name": "three equal", "args": ([4, 4, 4],)},
    {"name": "all equal", "args": ([7] * 9,)},
    {"name": "no duplicates", "args": ([1, 2, 3, 4],)},
    {"name": "every value exactly twice", "args": ([1, 1, 2, 2, 3, 3],)},
    {"name": "a run of three, then a pair", "args": ([1, 1, 1, 2, 2, 3],)},
    {"name": "long run at the start", "args": ([0, 0, 0, 0, 1, 2],)},
    {"name": "long run at the end", "args": ([1, 2, 3, 3, 3, 3],)},
    {"name": "mixed runs", "args": ([1, 1, 1, 2, 3, 3, 3, 3, 4, 4, 5, 5, 5],)},
    {"name": "negative values", "args": ([-5, -5, -5, -3, -3, 0, 0, 0],)},
    {"name": "largest values", "args": ([-(10**4)] * 3 + [10**4] * 3,)},
    {
        "name": "20,000 values from 0 to 999",
        "args": (
            sorted(rng.randint(0, 999) for rng in [random.Random(59)] for _ in range(20_000)),
        ),
    },
    {"name": "runs of one to three", "args": (runs(590, 4000, 3),)},
]


def brute(nums):
    """One valid answer: each value at most twice, then padding to the original length."""
    out = []
    for x in nums:
        if out.count(x) < 2:
            out.append(x)
    return out + nums[len(out) :]


def random_cases(rng: random.Random):
    for _ in range(200):
        yield (sorted(rng.randint(-2, 2) for _ in range(rng.randint(1, 12))),)
