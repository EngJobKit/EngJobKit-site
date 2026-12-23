"""Tests for Minimum Size Subarray Sum."""

import random
from bisect import bisect_left
from itertools import accumulate

SHOWN = [
    {"name": "Example 1", "args": (9, [3, 1, 4, 1, 5, 2]), "expect": 3},
    {"name": "Example 2", "args": (6, [1, 6, 2]), "expect": 1},
    {"name": "Example 3", "args": (20, [2, 3, 4]), "expect": 0},
]


def nearly_everything(n: int, seed: int) -> tuple[int, list[int]]:
    """n random digits 1..9 and a target just below their total: only windows covering almost the
    whole array qualify, so the scan from every start runs to the end."""
    rng = random.Random(seed)
    nums = [rng.randint(1, 9) for _ in range(n)]
    return sum(nums) - 5, nums


def big_at_the_end(n: int) -> tuple[int, list[int]]:
    """n - 3 ones, then three 10,000s, and a target of 30,000: the answer is the last three, and
    from every start the scan has to reach them."""
    return 30_000, [1] * (n - 3) + [10_000] * 3


HIDDEN = [
    {"name": "one element, enough", "args": (5, [5]), "expect": 1},
    {"name": "one element, not enough", "args": (6, [5]), "expect": 0},
    {"name": "only the whole array", "args": (10, [1, 2, 3, 4]), "expect": 4},
    {"name": "target 1", "args": (1, [7, 3]), "expect": 1},
    {"name": "first element alone", "args": (8, [9, 1, 1, 1]), "expect": 1},
    {"name": "last element alone", "args": (8, [1, 1, 1, 9]), "expect": 1},
    {"name": "shrink several steps at once", "args": (10, [1, 1, 1, 10]), "expect": 1},
    {"name": "all ones", "args": (4, [1, 1, 1, 1, 1, 1, 1]), "expect": 4},
    {"name": "best in the middle", "args": (15, [1, 2, 8, 9, 1, 2]), "expect": 2},
    {"name": "longer example", "args": (11, [5, 1, 3, 5, 10, 7, 4, 9, 2, 8]), "expect": 2},
    {"name": "target far above the total", "args": (10**9, [10_000] * 5), "expect": 0},
    {
        "name": "30,000 digits, target just below the total",
        "args": nearly_everything(30_000, seed=118),
        "limit_ms": 500,
    },
    {"name": "30,000 elements, answer at the end", "args": big_at_the_end(30_000), "limit_ms": 500},
]


def brute(target, nums):
    """Every subarray, summed with prefix sums: the shortest whose sum reaches target."""
    prefix = [0, *accumulate(nums)]
    best = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums) + 1):
            if prefix[j] - prefix[i] >= target and (best == 0 or j - i < best):
                best = j - i
    return best


def naive(target, nums):
    """The plausible O(n²) approach: from each start, run forwards until the sum reaches target.
    The inner scan is done by accumulate() and bisect at C speed, the fastest way to write it."""
    best = 0
    for i in range(len(nums)):
        sums = list(accumulate(nums[i:]))
        j = bisect_left(sums, target)
        if j < len(sums) and (best == 0 or j + 1 < best):
            best = j + 1
    return best


def random_cases(rng: random.Random):
    for _ in range(300):
        nums = [rng.randint(1, 9) for _ in range(rng.randint(1, 10))]
        yield (rng.randint(1, sum(nums) + 5), nums)
