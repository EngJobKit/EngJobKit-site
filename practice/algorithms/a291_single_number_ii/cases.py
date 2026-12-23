"""Tests for Single Number II. Expected outputs come from solution.py, checked against brute(),
which counts every value in a dict.

The time-limited test rejects calling nums.count(x) for each x, the quadratic approach (naive()).
No test can check extra space, so a dict of counts or sorting also passes: the follow-up's O(1)
space is for the solver and the interviewer to judge. Values stay within ±(2^31 - 1)."""

import random
from collections import Counter

INT_MAX = 2**31 - 1

SHOWN = [
    {"name": "Example 1", "args": ([6, 1, 6, 6],), "expect": 1},
    {"name": "Example 2", "args": ([-2, 5, 5, -2, -7, 5, -2],), "expect": -7},
    {"name": "Example 3", "args": ([42],), "expect": 42},
]


def triples_then_single(k: int, seed: int) -> list[int]:
    """k distinct values three times each, shuffled, then the single value last, where a scan
    that counts each value in turn reaches it only after counting everything else."""
    rng = random.Random(seed)
    values = rng.sample(range(-9999, 10_000), k + 1)
    single = values.pop()
    nums = values * 3
    rng.shuffle(nums)
    return nums + [single]


HIDDEN = [
    {"name": "one negative number", "args": ([-7],), "expect": -7},
    {"name": "the single number is 0", "args": ([3, 0, 3, 3],), "expect": 0},
    {"name": "0 appears three times", "args": ([0, 0, 9, 0],), "expect": 9},
    {"name": "single number first", "args": ([11, 2, 2, 2, 8, 8, 8],), "expect": 11},
    {"name": "triples side by side, single last", "args": ([1, 1, 1, 2, 2, 2, 3],), "expect": 3},
    {"name": "negative triples, positive single", "args": ([-4, -4, 6, -4],), "expect": 6},
    {"name": "positive triples, single -1", "args": ([7, 7, -1, 7],), "expect": -1},
    {"name": "values that share most bits", "args": ([1023, 1022, 1023, 1023, 1022, 1022, 1021],)},
    {
        "name": "largest triples, most negative single",
        "args": ([INT_MAX, -INT_MAX, INT_MAX, INT_MAX],),
        "expect": -INT_MAX,
    },
    {
        "name": "most negative triples, largest single",
        "args": ([-INT_MAX, -INT_MAX, INT_MAX, -INT_MAX],),
        "expect": INT_MAX,
    },
    {
        "name": "1,000 numbers, the single one large and negative",
        "args": (triples_then_single(333, 291)[:-1] + [-1_500_000_000],),
        "expect": -1_500_000_000,
    },
    {
        "name": "18,001 numbers, single last",
        "args": (triples_then_single(6000, 292),),
        "limit_ms": 500,
    },
]


def brute(nums):
    """Count every value; return the one seen once."""
    counts = Counter(nums)
    return next(x for x, c in counts.items() if c == 1)


def naive(nums):
    """Count each value with a scan of the whole list: O(n^2)."""
    for x in nums:
        if nums.count(x) == 1:
            return x


def random_cases(rng: random.Random):
    pools = [range(-9, 10), range(-1000, 1001), range(-INT_MAX, INT_MAX + 1)]
    for _ in range(200):
        pool = rng.choice(pools)
        values = rng.sample(pool, rng.randint(1, 7))
        nums = values[1:] * 3 + values[:1]
        rng.shuffle(nums)
        yield (nums,)
