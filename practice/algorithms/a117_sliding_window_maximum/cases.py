"""Tests for Sliding Window Maximum. brute() takes the maximum of every window with the built-in
max(), which is also the plausible slow approach the time-limited tests must reject."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([4, 2, 12, 3, 8, 6, 1], 3), "expect": [12, 12, 12, 8, 8]},
    {"name": "Example 2", "args": ([9, 7, 5, 3], 2), "expect": [9, 7, 5]},
    {"name": "Example 3", "args": ([-3, -1, -7], 3), "expect": [-1]},
]


def random_digits(n: int, k: int, seed: int) -> tuple[list[int], int]:
    """n random digits (small values keep the JSON small) and a window of k."""
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n)], k


def falling_steps(n: int, k: int) -> tuple[list[int], int]:
    """Values falling from 9 to 0 in ten steps: every window's maximum is its first element, so
    "keep the maximum and rescan when it leaves" rescans at every step."""
    return [9 - i * 10 // n for i in range(n)], k


HIDDEN = [
    {"name": "one element", "args": ([5], 1), "expect": [5]},
    {"name": "k = 1", "args": ([3, -2, 7, 0], 1), "expect": [3, -2, 7, 0]},
    {"name": "k = len(nums)", "args": ([1, 8, 2, 9, 3], 5), "expect": [9]},
    {"name": "increasing", "args": ([1, 2, 3, 4, 5, 6], 3), "expect": [3, 4, 5, 6]},
    {"name": "decreasing", "args": ([6, 5, 4, 3, 2, 1], 4), "expect": [6, 5, 4]},
    {"name": "all equal", "args": ([2, 2, 2, 2, 2], 2), "expect": [2, 2, 2, 2]},
    {"name": "repeated maximum leaves", "args": ([5, 1, 5, 1, 1, 1], 3), "expect": [5, 5, 5, 1]},
    {"name": "all negative", "args": ([-5, -2, -9, -1, -7], 2), "expect": [-2, -2, -1, -1]},
    {
        "name": "extreme values",
        "args": ([10_000, -10_000, 10_000, -10_000], 2),
        "expect": [10_000, 10_000, 10_000],
    },
    {"name": "maximum at the end", "args": ([1, 3, 1, 2, 0, 9], 3), "expect": [3, 3, 2, 9]},
    {"name": "valley", "args": ([7, 4, 1, 0, 2, 5, 8], 3), "expect": [7, 4, 2, 5, 8]},
    {
        "name": "30,000 digits, window of 15,000",
        "args": random_digits(30_000, 15_000, seed=117),
        "limit_ms": 500,
    },
    {
        "name": "30,000 falling values, window of 15,000",
        "args": falling_steps(30_000, 15_000),
        "limit_ms": 500,
    },
]


def brute(nums, k):
    """The maximum of every window."""
    return [max(nums[i : i + k]) for i in range(len(nums) - k + 1)]


def random_cases(rng: random.Random):
    for _ in range(300):
        nums = [rng.randint(-9, 9) for _ in range(rng.randint(1, 10))]
        yield (nums, rng.randint(1, len(nums)))
