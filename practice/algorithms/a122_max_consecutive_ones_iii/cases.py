"""Tests for Max Consecutive Ones III."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1], 1), "expect": 5},
    {"name": "Example 2", "args": ([0, 0, 1, 1, 0, 1, 1, 1, 0], 0), "expect": 3},
    {"name": "Example 3", "args": ([0, 1, 0, 0, 1], 3), "expect": 5},
]


def half_zeros(n: int, k: int, seed: int) -> tuple[list[int], int]:
    """Random bits, about half of them 0, and a large k: every start of the brute force runs
    about 2k elements before it meets k + 1 zeros."""
    rng = random.Random(seed)
    return [rng.randint(0, 1) for _ in range(n)], k


def ones_at_the_end(n: int, k: int, seed: int) -> tuple[list[int], int]:
    """Bits that turn from mostly 0 to mostly 1, so the best window is at the end."""
    rng = random.Random(seed)
    return [1 if rng.random() < i / n else 0 for i in range(n)], k


HIDDEN = [
    {"name": "one 1", "args": ([1], 0), "expect": 1},
    {"name": "one 0, no changes", "args": ([0], 0), "expect": 0},
    {"name": "one 0, one change", "args": ([0], 1), "expect": 1},
    {"name": "all zeros, no changes", "args": ([0, 0, 0], 0), "expect": 0},
    {"name": "all zeros, some changes", "args": ([0, 0, 0, 0], 2), "expect": 2},
    {"name": "all ones", "args": ([1, 1, 1, 1], 0), "expect": 4},
    {"name": "k = len(nums)", "args": ([0, 1, 0, 1, 0], 5), "expect": 5},
    {"name": "best run at the start", "args": ([1, 1, 0, 1, 0, 0, 0, 1], 1), "expect": 4},
    {"name": "best run at the end", "args": ([1, 0, 0, 0, 1, 1, 0, 1, 1], 1), "expect": 5},
    {"name": "alternating", "args": ([1, 0, 1, 0, 1, 0, 1], 2), "expect": 5},
    {"name": "jump past a block of ones", "args": ([0, 1, 1, 1, 1, 0, 0, 1], 1), "expect": 5},
    {"name": "longer example", "args": ([0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1], 3)},
    {
        "name": "30,000 random bits, k = 10,000",
        "args": half_zeros(30_000, 10_000, seed=122),
        "limit_ms": 500,
    },
    {
        "name": "30,000 bits, best window at the end",
        "args": ones_at_the_end(30_000, 5_000, seed=1220),
        "limit_ms": 500,
    },
]


def brute(nums, k):
    """Every subarray: the longest with at most k zeros."""
    best = 0
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            if nums[i : j + 1].count(0) <= k:
                best = max(best, j - i + 1)
    return best


def naive(nums, k):
    """The plausible O(n²) approach: from each start, extend until a (k + 1)-th zero."""
    best = 0
    for i in range(len(nums)):
        zeros = 0
        for j in range(i, len(nums)):
            zeros += nums[j] == 0
            if zeros > k:
                break
            best = max(best, j - i + 1)
    return best


def random_cases(rng: random.Random):
    for _ in range(300):
        nums = [rng.randint(0, 1) for _ in range(rng.randint(1, 12))]
        yield (nums, rng.randint(0, len(nums)))
