"""Tests for Summary Ranges. Expected outputs come from solution.py, checked against brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 2, 3, 7, 9, 10],), "expect": ["1->3", "7", "9->10"]},
    {"name": "Example 2", "args": ([-3, -2, 0, 2, 3, 4],), "expect": ["-3->-2", "0", "2->4"]},
    {"name": "Example 3", "args": ([],), "expect": []},
]

# -2^31 is left out: the Java and C++ types become 64-bit when a test holds a value whose
# absolute value exceeds 2^31 - 1, and the statement keeps nums[i] strictly inside +-2^31.
LOW, HIGH = -(2**31 - 1), 2**31 - 1


def runs_and_gaps(n: int, seed: int) -> list[int]:
    """n numbers in runs of 1 to 40 consecutive integers, separated by gaps of 1 or 2 missing
    numbers. Asking `x - 1 in nums` and `x + 1 in nums` of the list scans it for every number."""
    rng = random.Random(seed)
    nums: list[int] = []
    x = 0
    while len(nums) < n:
        for _ in range(rng.randint(1, 40)):
            nums.append(x)
            x += 1
        x += rng.randint(1, 2)
    return nums[:n]


HIDDEN = [
    {"name": "one number", "args": ([5],), "expect": ["5"]},
    {"name": "zero", "args": ([0],), "expect": ["0"]},
    {"name": "two consecutive numbers", "args": ([3, 4],), "expect": ["3->4"]},
    {"name": "two numbers with a gap", "args": ([3, 5],), "expect": ["3", "5"]},
    {"name": "one run across zero", "args": ([-2, -1, 0, 1, 2],), "expect": ["-2->2"]},
    {"name": "no two consecutive", "args": ([1, 3, 5, 7],), "expect": ["1", "3", "5", "7"]},
    {
        "name": "single numbers at both ends",
        "args": ([0, 2, 3, 4, 6],),
        "expect": ["0", "2->4", "6"],
    },
    {"name": "runs at both ends", "args": ([1, 2, 4, 6, 7],), "expect": ["1->2", "4", "6->7"]},
    {
        "name": "the most negative and the largest values",
        "args": ([LOW, LOW + 1, HIGH],),
        "expect": ["-2147483647->-2147483646", "2147483647"],
    },
    {"name": "a run ending at the largest value", "args": ([HIGH - 1, HIGH],)},
    {"name": "only the two extremes", "args": ([LOW, HIGH],)},
    {"name": "a long run, then one more", "args": (list(range(-50, 50)) + [60],)},
    {
        "name": "16,000 numbers in runs and gaps",
        "args": (runs_and_gaps(16_000, 78),),
        "limit_ms": 500,
    },
    {
        "name": "14,000 numbers, one run",
        "args": (list(range(-7_000, 7_000)),),
        "expect": ["-7000->6999"],
        "limit_ms": 500,
    },
]


def brute(nums):
    """Group each number with the previous one when they differ by exactly 1."""
    groups: list[list[int]] = []
    for x in nums:
        if groups and groups[-1][-1] == x - 1:
            groups[-1].append(x)
        else:
            groups.append([x])
    return [str(g[0]) if len(g) == 1 else f"{g[0]}->{g[-1]}" for g in groups]


def naive(nums):
    """The O(n²) approach the large tests must reject: ask whether each number's neighbours are
    in the list (each `in` scans the list from the front)."""
    ranges = []
    start = 0
    for x in nums:
        if x - 1 not in nums:
            start = x
        if x + 1 not in nums:
            ranges.append(str(start) if start == x else f"{start}->{x}")
    return ranges


def random_cases(rng: random.Random):
    for _ in range(250):
        nums = sorted(rng.sample(range(-12, 12), rng.randint(0, 12)))
        yield (nums,)
    for _ in range(50):  # near the extremes
        base = rng.choice((LOW, HIGH - 9))
        yield (sorted(rng.sample(range(base, base + 10), rng.randint(1, 6))),)
