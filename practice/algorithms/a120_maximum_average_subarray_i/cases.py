"""Tests for Maximum Average Subarray I. The answer is a float, so checker.py accepts anything
within 1e-5 of the reference. brute() sums every window with the built-in sum(), which is also the
plausible slow approach the time-limited tests must reject."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 7, -1, 4, 9, -3], 2), "expect": 6.5},
    {"name": "Example 2", "args": ([-4, -2, -8], 2), "expect": -3.0},
    {"name": "Example 3", "args": ([5], 1), "expect": 5.0},
]


def random_digits(n: int, k: int, seed: int) -> tuple[list[int], int]:
    rng = random.Random(seed)
    return [rng.randint(-9, 9) for _ in range(n)], k


def better_at_the_end(n: int, k: int, seed: int) -> tuple[list[int], int]:
    """Digits that drift upwards, so the best window is the last one."""
    rng = random.Random(seed)
    return [rng.randint(-9, 9) + 9 * i // n for i in range(n)], k


HIDDEN = [
    {"name": "k = len(nums)", "args": ([1, 2, 3, 4], 4), "expect": 2.5},
    {"name": "k = 1", "args": ([3, -1, 8, 2], 1), "expect": 8.0},
    {"name": "all negative", "args": ([-5, -3, -9, -1], 3), "expect": -13 / 3},
    {"name": "best window at the start", "args": ([9, 9, 1, 1, 1], 2), "expect": 9.0},
    {"name": "best window at the end", "args": ([1, 1, 1, 9, 9], 2), "expect": 9.0},
    {"name": "all equal", "args": ([4, 4, 4, 4], 3), "expect": 4.0},
    {"name": "average isn't a whole number", "args": ([1, 2, 2], 3), "expect": 5 / 3},
    {"name": "all zeros", "args": ([0, 0, 0], 2), "expect": 0.0},
    {"name": "mixed signs", "args": ([5, -10, 6, -1, 7, 0, -3], 3), "expect": 4.0},
    {"name": "extreme values", "args": ([10_000] * 3 + [-10_000] * 3, 3), "expect": 10_000.0},
    {"name": "all at the minimum", "args": ([-10_000] * 4, 2), "expect": -10_000.0},
    {
        "name": "30,000 digits, window of 12,000",
        "args": random_digits(30_000, 12_000, seed=120),
        "limit_ms": 500,
    },
    {
        "name": "30,000 digits, best window at the end",
        "args": better_at_the_end(30_000, 15_000, seed=1200),
        "limit_ms": 500,
    },
]


def brute(nums, k):
    """Sum every window of length k."""
    return max(sum(nums[i : i + k]) for i in range(len(nums) - k + 1)) / k


def random_cases(rng: random.Random):
    for _ in range(300):
        nums = [rng.randint(-9, 9) for _ in range(rng.randint(1, 10))]
        yield (nums, rng.randint(1, len(nums)))
