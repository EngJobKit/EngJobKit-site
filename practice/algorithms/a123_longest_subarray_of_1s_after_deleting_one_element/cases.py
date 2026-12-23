"""Tests for Longest Subarray of 1s After Deleting One Element."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 1, 0, 1, 1, 1, 0, 1],), "expect": 5},
    {"name": "Example 2", "args": ([1, 1, 1],), "expect": 2},
    {"name": "Example 3", "args": ([0, 0, 0],), "expect": 0},
]


def random_bits(n: int, seed: int) -> tuple[list[int]]:
    rng = random.Random(seed)
    return ([rng.randint(0, 1) for _ in range(n)],)


def short_runs_then_long(n: int, seed: int) -> tuple[list[int]]:
    """Short runs of 1s between single 0s, then two long runs split by one 0 at the very end:
    the best deletion is the last 0, and there are thousands of 0s to try before it."""
    rng = random.Random(seed)
    nums: list[int] = []
    while len(nums) < n - 2_001:
        nums += [1] * rng.randint(0, 4) + [0]
    nums = nums[: n - 2_001]
    return (nums + [1] * 1_000 + [0] + [1] * 1_000,)


HIDDEN = [
    {"name": "one 1", "args": ([1],), "expect": 0},
    {"name": "one 0", "args": ([0],), "expect": 0},
    {"name": "two 1s", "args": ([1, 1],), "expect": 1},
    {"name": "zero at the start", "args": ([0, 1, 1],), "expect": 2},
    {"name": "zero at the end", "args": ([1, 1, 1, 0],), "expect": 3},
    {"name": "two zeros in a row", "args": ([1, 0, 0, 1],), "expect": 1},
    {"name": "one zero in the middle", "args": ([1, 1, 0, 1, 1],), "expect": 4},
    {"name": "best join at the end", "args": ([1, 0, 1, 0, 0, 1, 1, 0, 1, 1],), "expect": 4},
    {"name": "alternating", "args": ([1, 0, 1, 0, 1, 0, 1],), "expect": 2},
    {"name": "a single 1 among zeros", "args": ([0, 0, 1, 0, 0],), "expect": 1},
    {"name": "all ones", "args": ([1] * 9,), "expect": 8},
    {"name": "longer example", "args": ([0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0],)},
    {"name": "30,000 random bits", "args": random_bits(30_000, seed=123), "limit_ms": 500},
    {
        "name": "30,000 bits, best join at the end",
        "args": short_runs_then_long(30_000, seed=1230),
        "limit_ms": 500,
    },
]


def brute(nums):
    """Every deletion, then the longest run of 1s in what's left."""
    best = 0
    for i in range(len(nums)):
        run = 0
        for x in nums[:i] + nums[i + 1 :]:
            run = run + 1 if x == 1 else 0
            best = max(best, run)
    return best


def naive(nums):
    """The plausible O(n²) approach, with the run measuring done at C speed: delete each element
    in turn, split what's left at the zeros, and take the longest piece."""
    s = "".join(map(str, nums))
    return max(max(map(len, (s[:i] + s[i + 1 :]).split("0"))) for i in range(len(s)))


def random_cases(rng: random.Random):
    for _ in range(300):
        p = rng.random()
        yield ([1 if rng.random() < p else 0 for _ in range(rng.randint(1, 12))],)
