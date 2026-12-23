"""Tests for Max Number of K-Sum Pairs. Expected outputs come from solution.py, checked against
brute(), which tries every way of pairing the elements (small inputs only)."""

import random

K = 2000


def few_pairs(n: int, pairs: int, seed: int) -> list[int]:
    """n numbers between K/2 and K, which can't pair with each other, plus partners for a few of
    them at the front. Searching the rest of the list for each number's partner scans it all."""
    rng = random.Random(seed)
    big = [rng.randint(K // 2 + 1, K - 1) for _ in range(n - pairs)]
    partners = [K - x for x in rng.sample(big, pairs)]
    return partners + big


def no_pairs(n: int, seed: int) -> list[int]:
    """Every number is more than half of K, so no two of them reach it."""
    rng = random.Random(seed)
    return [rng.randint(K // 2 + 1, 3 * K) for _ in range(n)]


SHOWN = [
    {"name": "Example 1", "args": ([2, 5, 4, 3, 1, 6], 7), "expect": 3},
    {"name": "Example 2", "args": ([1, 4, 4, 1, 4], 5), "expect": 2},
    {"name": "Example 3", "args": ([5, 5, 5], 10), "expect": 1},
]

HIDDEN = [
    {"name": "one number", "args": ([5], 10), "expect": 0},
    {"name": "one pair", "args": ([3, 4], 7), "expect": 1},
    {"name": "no pairs", "args": ([1, 2, 3], 10), "expect": 0},
    {"name": "half of k, even count", "args": ([4, 4, 4, 4], 8), "expect": 2},
    {"name": "a lone half of k", "args": ([5, 1, 2], 10), "expect": 0},
    {"name": "uneven counts", "args": ([1, 1, 1, 6], 7), "expect": 1},
    {"name": "each element used once", "args": ([2, 2, 5, 5, 5], 7), "expect": 2},
    {"name": "two groups with leftovers", "args": ([1, 5, 3, 3, 3, 5], 6), "expect": 2},
    {"name": "numbers bigger than k", "args": ([10, 20, 3, 4], 7), "expect": 1},
    {"name": "k smaller than every number", "args": ([5, 6, 7], 2), "expect": 0},
    {"name": "k = 2 and five 1s", "args": ([1, 1, 1, 1, 1], 2), "expect": 2},
    {"name": "large values", "args": ([10**9 - 1, 1, 10**9, 10**9], 10**9), "expect": 1},
    {
        "name": "20,000 numbers, 300 pairs",
        "args": (few_pairs(20_000, 300, 113), K),
        "limit_ms": 500,
    },
    {
        "name": "20,000 numbers, no pairs",
        "args": (no_pairs(20_000, 114), K),
        "expect": 0,
        "limit_ms": 500,
    },
]


def brute(nums, k):
    """Every way of pairing: the first element either stays unpaired or pairs with a later one
    whose value completes k."""

    def best(rest: tuple[int, ...]) -> int:
        if len(rest) < 2:
            return 0
        first, others = rest[0], rest[1:]
        result = best(others)  # leave the first element unpaired
        for i, y in enumerate(others):
            if first + y == k:
                result = max(result, 1 + best(others[:i] + others[i + 1 :]))
        return result

    return best(tuple(nums))


def naive(nums, k):
    """The O(n²) approach the large tests reject: search the rest of the list for each number's
    partner, and remove both."""
    rest = list(nums)
    ops = 0
    while rest:
        x = rest.pop()
        if k - x in rest:
            rest.remove(k - x)
            ops += 1
    return ops


def random_cases(rng: random.Random):
    for _ in range(300):
        k = rng.randint(2, 8)
        yield ([rng.randint(1, 8) for _ in range(rng.randint(1, 9))], k)
