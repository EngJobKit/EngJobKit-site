"""Tests for Next Greater Element in a Circular Array. Expected outputs come from solution.py,
checked against brute(), which walks round the circle from every position."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 8, 4, 1, 6],), "expect": [8, -1, 6, 6, 8]},
    {"name": "Example 2", "args": ([9, 7, 5, 2],), "expect": [-1, 9, 9, 9]},
    {"name": "Example 3", "args": ([4, 4, 4],), "expect": [-1, -1, -1]},
]


def falling(n: int) -> list[int]:
    """n, n - 1, ..., 1: every number but the first finds its answer, n, only after going all the
    way round, so scanning from each position takes about n²/2 steps."""
    return list(range(n, 0, -1))


def plateau_then_peak(n: int) -> list[int]:
    """n - 1 equal numbers and then a greater one: every scan runs to the end of the list, with
    no second trip needed."""
    return [5] * (n - 1) + [6]


HIDDEN = [
    {"name": "one number", "args": ([7],), "expect": [-1]},
    {"name": "two numbers, rising", "args": ([1, 2],), "expect": [2, -1]},
    {"name": "two numbers, falling", "args": ([2, 1],), "expect": [-1, 2]},
    {"name": "rising", "args": ([1, 2, 3, 4, 5],), "expect": [2, 3, 4, 5, -1]},
    {"name": "the largest number appears twice", "args": ([5, 3, 5, 1],), "expect": [-1, 5, -1, 5]},
    {
        "name": "equal numbers share an answer",
        "args": ([2, 2, 3, 2, 2],),
        "expect": [3, 3, -1, 3, 3],
    },
    {
        "name": "the first greater number, not the greatest",
        "args": ([6, 2, 4, 9, 5],),
        "expect": [9, 4, 9, -1, 6],
    },
    {
        "name": "going round, the first greater number again",
        "args": ([1, 4, 7, 9, 3, 2],),
        "expect": [4, 7, 9, -1, 4, 4],
    },
    {"name": "zeros", "args": ([0, 0, 1, 0],), "expect": [1, 1, -1, 1]},
    {
        "name": "large values",
        "args": ([10**9, 0, 10**9 - 1],),
        "expect": [-1, 10**9 - 1, 10**9],
    },
    {
        "name": "300 random numbers",
        "args": ([rng.randint(0, 99) for rng in [random.Random(53)] for _ in range(300)],),
    },
    {"name": "12,000 falling numbers", "args": (falling(12_000),), "limit_ms": 500},
    {
        "name": "20,000 numbers, all equal but the last",
        "args": (plateau_then_peak(20_000),),
        "limit_ms": 500,
    },
]


def brute(nums):
    """Walk round the circle from every position until something greater turns up."""
    n = len(nums)
    answer = []
    for i, x in enumerate(nums):
        found = -1
        for step in range(1, n):
            if nums[(i + step) % n] > x:
                found = nums[(i + step) % n]
                break
        answer.append(found)
    return answer


def naive(nums):
    """The same O(n²) walk, written as fast as Python allows: slices instead of index arithmetic
    and next() instead of an inner loop."""
    return [next((y for y in nums[i + 1 :] + nums[:i] if y > x), -1) for i, x in enumerate(nums)]


def random_cases(rng: random.Random):
    for _ in range(400):
        n = rng.randint(1, 10)
        top = rng.choice([2, 5, 20])  # a small range makes many equal numbers
        yield ([rng.randint(0, top) for _ in range(n)],)
