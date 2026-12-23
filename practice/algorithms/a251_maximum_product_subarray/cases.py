"""Tests for Maximum Product Subarray. Expected outputs come from solution.py, checked against
brute(). Every input keeps every subarray product inside 32 bits, as the constraints promise."""

import itertools
import operator
import random

SHOWN = [
    {"name": "Example 1", "args": ([-2, 3, -4],), "expect": 24},
    {"name": "Example 2", "args": ([5, -1, 2, 0, 3],), "expect": 5},
    {"name": "Example 3", "args": ([-7],), "expect": -7},
]

LIMIT = 2**31 - 1


def safe_array(n: int, seed: int, zero_every: int, big_tail: int) -> list[int]:
    """n values in -10..10 whose subarray products all fit in 32 bits. Between zeros, the product
    of the absolute values stays at most 2^31 - 1, which bounds every subarray product there.
    Values bigger than 1 go only into the last big_tail positions, so the best subarray sits at
    the end, where a scan from the left finds it last."""
    rng = random.Random(seed)
    out = []
    size = 1  # product of the absolute values since the last zero
    for i in range(n):
        if zero_every and rng.randrange(zero_every) == 0:
            out.append(0)
            size = 1
            continue
        v = rng.randint(2, 10) if i >= n - big_tail else 1
        if size * v > LIMIT:
            v = 1
        size *= v
        out.append(v if rng.random() < 0.5 else -v)
    return out


HIDDEN = [
    {"name": "one positive", "args": ([4],), "expect": 4},
    {"name": "one zero", "args": ([0],), "expect": 0},
    {"name": "zero beats two negatives apart", "args": ([-3, 0, -5],), "expect": 0},
    {"name": "two negatives", "args": ([-2, -3],), "expect": 6},
    {"name": "three negatives: drop one end", "args": ([-1, -2, -3],), "expect": 6},
    {"name": "odd negatives in the middle", "args": ([2, -3, 4, -1, -2],), "expect": 24},
    {"name": "smallest product becomes the largest", "args": ([2, -5, -2, -4, 3],), "expect": 24},
    {"name": "zero splits the array", "args": ([6, -1, 0, 3, 3],), "expect": 9},
    {"name": "minus ones", "args": ([-1, -1],), "expect": 1},
    {"name": "largest answer", "args": ([10] * 9,), "expect": 1_000_000_000},
    {"name": "nine -10s", "args": ([-10] * 9,), "expect": 100_000_000},
    {"name": "zeros everywhere", "args": ([0, -2, 0, -3, 0],), "expect": 0},
    # All O(n^2) subarrays take seconds at 20,000 values, even with the products built in C.
    {
        "name": "20,000 values, no zeros",
        "args": (safe_array(20_000, seed=251, zero_every=0, big_tail=60),),
        "limit_ms": 500,
    },
    {
        "name": "20,000 values with zeros",
        "args": (safe_array(20_000, seed=2510, zero_every=400, big_tail=20_000),),
        "limit_ms": 500,
    },
]


def brute(nums):
    """Every subarray, product computed from scratch."""
    best = None
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            p = 1
            for x in nums[i : j + 1]:
                p *= x
            best = p if best is None else max(best, p)
    return best


def naive(nums):
    """All O(n^2) subarrays, each start's running products built by accumulate (in C)."""
    best = nums[0]
    for i in range(len(nums)):
        best = max(best, max(itertools.accumulate(nums[i:], operator.mul)))
    return best


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 10)
        # Small values keep every product inside 32 bits: |product| <= 5^10 < 2^31.
        yield ([rng.randint(-5, 5) for _ in range(n)],)
