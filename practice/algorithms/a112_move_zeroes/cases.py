"""Tests for Move Zeroes. The method changes nums in place and returns nothing; each test checks
nums after the call ("check": "arg0" in problem.json). Expected outputs come from solution.py,
checked against brute().

The large tests reject removing each zero with list.remove and appending it (remove searches from
the front every time). Deleting by index (nums.pop(i)) is O(n²) too, but its shifting is one memory
move and may pass in Python; the explanation says so."""

import random


def zeros_at_the_back(n: int, zeros: int, seed: int) -> list[int]:
    """Non-zero digits, then the zeros: already done, but list.remove has to search past every
    non-zero for each zero."""
    rng = random.Random(seed)
    return [rng.randint(1, 9) for _ in range(n - zeros)] + [0] * zeros


def half_zeros(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [0 if rng.random() < 0.5 else rng.randint(1, 9) for _ in range(n)]


SHOWN = [
    {"name": "Example 1", "args": ([4, 0, 5, 0, 0, 3],), "expect": [4, 5, 3, 0, 0, 0]},
    {"name": "Example 2", "args": ([0, 0, 7],), "expect": [7, 0, 0]},
    {"name": "Example 3", "args": ([6, -2, 8],), "expect": [6, -2, 8]},
]

HIDDEN = [
    {"name": "one zero", "args": ([0],), "expect": [0]},
    {"name": "one number", "args": ([5],), "expect": [5]},
    {"name": "all zeros", "args": ([0, 0, 0, 0],), "expect": [0, 0, 0, 0]},
    {"name": "a zero first", "args": ([0, 1],), "expect": [1, 0]},
    {"name": "zeros already at the back", "args": ([1, 2, 0, 0],), "expect": [1, 2, 0, 0]},
    {"name": "two zeros in a row, then a number", "args": ([0, 0, 1],), "expect": [1, 0, 0]},
    {"name": "zeros between equal numbers", "args": ([1, 0, 0, 1],), "expect": [1, 1, 0, 0]},
    {"name": "alternating", "args": ([0, 3, 0, 2, 0, 1],), "expect": [3, 2, 1, 0, 0, 0]},
    {"name": "negative numbers", "args": ([-1, 0, -5, 0, 2],), "expect": [-1, -5, 2, 0, 0]},
    {
        "name": "extreme values",
        "args": ([0, 2**31 - 1, 0, -(2**31 - 1)],),
        "expect": [2**31 - 1, -(2**31 - 1), 0, 0],
    },
    {"name": "order kept among many", "args": ([9, 0, 8, 7, 0, 0, 6, 5, 0, 4, 3, 2, 1, 0],)},
    {
        "name": "20,000 numbers, then 10,000 zeros",
        "args": (zeros_at_the_back(30_000, 10_000, 112),),
        "limit_ms": 500,
    },
    {
        "name": "30,000 numbers, half of them zeros",
        "args": (half_zeros(30_000, 113),),
        "limit_ms": 500,
    },
]


def brute(nums):
    """Returns the array the test expects nums to become."""
    kept = [x for x in nums if x != 0]
    return kept + [0] * (len(nums) - len(kept))


def naive(nums):
    """The O(n²) approach the large tests reject: remove each zero and append it."""
    for _ in range(nums.count(0)):
        nums.remove(0)
        nums.append(0)
    return nums


def random_cases(rng: random.Random):
    for _ in range(300):
        yield ([rng.choice([0, 0, 0, 1, 2, -3, 4]) for _ in range(rng.randint(1, 10))],)
