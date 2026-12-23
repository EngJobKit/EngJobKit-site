"""Tests for Find Pivot Index. Expected outputs come from solution.py, checked against brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 4, 1, 3, 3],), "expect": 2},
    {"name": "Example 2", "args": ([5, -3, 3],), "expect": 0},
    {"name": "Example 3", "args": ([1, 2, 3],), "expect": -1},
]


def pivot_near_the_end(n: int, seed: int) -> list[int]:
    """n numbers whose only pivot is 150 places from the end. The left part is small positive
    numbers, so its sum only grows; the last 150 numbers are large and add up to exactly that
    sum. Every index before the pivot has more on its right than on its left, so a scan from the
    left reaches the answer only near the end, recomputing two sums at every step."""
    rng = random.Random(seed)
    tail = 150
    left = [rng.randint(1, 9) for _ in range(n - tail - 1)]
    target = sum(left)
    right = [target // tail] * tail
    for i in range(target % tail):
        right[i] += 1
    return left + [rng.randint(0, 9)] + right


def no_pivot(n: int, seed: int) -> list[int]:
    """n (even) odd numbers, so the total is even. A pivot needs left + nums[i] + right = total
    with left = right, that is 2 * left + nums[i] = total, which is odd: there is no pivot, and a
    scan checks every index."""
    rng = random.Random(seed)
    return [rng.choice((-9, -7, -5, -3, -1, 1, 3, 5, 7, 9)) for _ in range(n)]


HIDDEN = [
    {"name": "one element", "args": ([7],), "expect": 0},
    {"name": "one zero", "args": ([0],), "expect": 0},
    {"name": "two elements, pivot first", "args": ([4, 0],), "expect": 0},
    {"name": "two elements, pivot last", "args": ([0, 4],), "expect": 1},
    {"name": "two elements, no pivot", "args": ([1, -1],), "expect": -1},
    {"name": "all zeros: every index is a pivot", "args": ([0, 0, 0, 0],), "expect": 0},
    {"name": "two pivots: the left one", "args": ([2, 0, 0, 2],), "expect": 1},
    {"name": "pivot at the last index", "args": ([-2, 2, 5],), "expect": 2},
    {"name": "negative numbers", "args": ([-4, 2, 7, -1, -1],), "expect": 2},
    {"name": "total is zero, pivot first", "args": ([0, 3, -3],), "expect": 0},
    {"name": "extreme values", "args": ([1000, 1000, -1000, 1000, 1000],), "expect": 1},
    {"name": "longer, no pivot", "args": ([3, 1, 4, 1, 5, 9, 2, 6],), "expect": -1},
    {
        "name": "20,000 numbers, the pivot near the end",
        "args": (pivot_near_the_end(20_000, 99),),
        "limit_ms": 500,
    },
    {"name": "20,000 numbers, no pivot", "args": (no_pivot(20_000, 100),), "limit_ms": 500},
]


def brute(nums):
    for i in range(len(nums)):
        left = 0
        for j in range(i):
            left += nums[j]
        right = 0
        for j in range(i + 1, len(nums)):
            right += nums[j]
        if left == right:
            return i
    return -1


def naive(nums):
    """The O(n²) approach the large tests must reject: both sums recomputed for every index,
    with the adding done in C by sum(), so it is much faster than brute()."""
    for i in range(len(nums)):
        if sum(nums[:i]) == sum(nums[i + 1 :]):
            return i
    return -1


def random_cases(rng: random.Random):
    for _ in range(300):  # small values, so pivots are common
        yield ([rng.randint(-3, 3) for _ in range(rng.randint(1, 9))],)
