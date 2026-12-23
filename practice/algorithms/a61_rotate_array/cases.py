"""Tests for Rotate Array. The method rotates nums in place and returns nothing, so the test
reads nums afterwards ("check": "arg0" in problem.json).

The time limits catch rotating one step at a time without first reducing k modulo n (k goes up
to 10^9). They can't catch the O(n)-space versions (slicing or a second array), which are as
fast as the reversals; the explanation says why the interviewer still asks for O(1) space."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([10, 20, 30, 40, 50], 2), "expect": [40, 50, 10, 20, 30]},
    {"name": "Example 2", "args": ([1, 2, 3], 4), "expect": [3, 1, 2]},
    {"name": "Example 3", "args": ([5, -1, 0, 9], 4), "expect": [5, -1, 0, 9]},
]

HIDDEN = [
    {"name": "one element, k = 0", "args": ([5], 0), "expect": [5]},
    {"name": "one element, k = 7", "args": ([5], 7), "expect": [5]},
    {"name": "two elements", "args": ([1, 2], 1), "expect": [2, 1]},
    {"name": "k = 0", "args": ([3, 1, 4, 1, 5], 0)},
    {"name": "k = n - 1", "args": ([1, 2, 3, 4], 3), "expect": [2, 3, 4, 1]},
    {"name": "k = 2n + 1", "args": ([1, 2, 3, 4, 5], 11), "expect": [5, 1, 2, 3, 4]},
    {"name": "k shares a factor with n", "args": ([1, 2, 3, 4, 5, 6], 4)},
    {"name": "seven elements, k = 3", "args": ([7, 6, 5, 4, 3, 2, 1], 3)},
    {"name": "duplicates", "args": ([1, 1, 2, 2, 1], 2)},
    {"name": "largest values", "args": ([-(10**9), 0, 10**9], 1)},
    {
        "name": "40,000 elements, k = 12,345",
        "args": ([rng.randint(0, 9) for rng in [random.Random(61)] for _ in range(40_000)], 12_345),
    },
    {"name": "six elements, k = 10^9", "args": ([1, 2, 3, 4, 5, 6], 10**9), "limit_ms": 500},
    {
        "name": "30,000 elements, k = 999,999,937",
        "args": (
            [rng.randint(0, 9) for rng in [random.Random(610)] for _ in range(30_000)],
            999_999_937,
        ),
        "limit_ms": 500,
    },
]


def brute(nums, k):
    k %= len(nums)
    return nums[len(nums) - k :] + nums[: len(nums) - k]


def naive(nums, k):
    """The slow approach the time limits reject: rotate one step at a time, k times, without
    reducing k modulo n. Each step runs in C (pop and insert), but k is up to 10^9."""
    for _ in range(k):
        nums.insert(0, nums.pop())


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 9)
        yield ([rng.randint(-9, 9) for _ in range(n)], rng.randint(0, 25))
