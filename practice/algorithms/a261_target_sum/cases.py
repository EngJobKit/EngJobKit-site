"""Tests for Target Sum. Expected outputs come from solution.py, checked against brute().

The statement allows up to 30 numbers (LeetCode allows 20), so that the time-limited tests reject
trying all 2^n sign choices: 2^20 takes a fraction of a second, 2^30 takes minutes. With at most
30 numbers every count, including the answer, is at most 2^30 and fits in 32 bits."""

import random
from itertools import product

SHOWN = [
    {"name": "Example 1", "args": ([1, 2, 3, 4], 2), "expect": 2},
    {"name": "Example 2", "args": ([5], -5), "expect": 1},
    {"name": "Example 3", "args": ([0, 0, 1], 1), "expect": 4},
    {"name": "Example 4", "args": ([3, 5], 1), "expect": 0},
]


def thirty_numbers(seed: int, total: int) -> list[int]:
    """30 positive numbers that add up to exactly `total`."""
    rng = random.Random(seed)
    cuts = sorted(rng.sample(range(1, total), 29))
    return [b - a for a, b in zip([0, *cuts], [*cuts, total], strict=True)]


HIDDEN = [
    {"name": "one number, positive", "args": ([7], 7), "expect": 1},
    {"name": "one zero", "args": ([0], 0), "expect": 2},
    {"name": "target beyond the sum", "args": ([1, 2, 3], 7), "expect": 0},
    {"name": "target below minus the sum", "args": ([1, 2, 3], -7), "expect": 0},
    {"name": "all minus", "args": ([4, 1, 6], -11), "expect": 1},
    {"name": "wrong parity", "args": ([2, 4, 6, 8], 3), "expect": 0},
    {"name": "equal numbers", "args": ([1, 1, 1, 1, 1], 3), "expect": 5},
    {"name": "target 0", "args": ([1, 2, 1, 2], 0), "expect": 4},
    {"name": "a big number and zeros", "args": ([0, 1000, 0], -1000), "expect": 4},
    {"name": "fourteen numbers", "args": ([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7], 10)},
    # 2^30 sign choices: trying them all never finishes, but the totals are few.
    {"name": "thirty zeros", "args": ([0] * 30, 0), "expect": 1073741824, "limit_ms": 500},
    {"name": "thirty ones", "args": ([1] * 30, 0), "expect": 155117520, "limit_ms": 500},
    {
        "name": "30 numbers adding up to 1,000",
        "args": (thirty_numbers(61, 1000), 0),
        "limit_ms": 500,
    },
    {
        "name": "30 numbers, negative target",
        "args": (thirty_numbers(494, 999), -333),
        "limit_ms": 500,
    },
]


def brute(nums, target):
    """Try every sign choice (small inputs only)."""
    return sum(
        1
        for signs in product((1, -1), repeat=len(nums))
        if sum(s * x for s, x in zip(signs, nums, strict=True)) == target
    )


def naive(nums, target):
    """The plain recursion without a memo: add or subtract each number, 2^n leaves."""

    def count(i, total):
        if i == len(nums):
            return 1 if total == target else 0
        return count(i + 1, total + nums[i]) + count(i + 1, total - nums[i])

    return count(0, 0)


def random_cases(rng: random.Random):
    for _ in range(300):
        nums = [rng.randint(0, 6) for _ in range(rng.randint(1, 9))]
        yield nums, rng.randint(-12, 12)
