"""Tests for Contiguous Array. Expected outputs come from solution.py, checked against brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 1, 0, 1],), "expect": 2},
    {"name": "Example 2", "args": ([0, 0, 1, 0, 1, 1, 0],), "expect": 6},
    {"name": "Example 3", "args": ([1, 1, 1],), "expect": 0},
]


def drifting(n: int, seed: int) -> list[int]:
    """n values, three quarters of them 1s: the running balance climbs steadily, so each value of
    it appears only a few times, close together. Balanced subarrays exist but are short, and a
    search for the last index with the same balance has to look far for every index."""
    rng = random.Random(seed)
    return [1 if rng.random() < 0.75 else 0 for _ in range(n)]


def up_then_down(n: int, seed: int) -> list[int]:
    """A drifting first half (mostly 1s) and a second half that drifts back down (mostly 0s),
    ending exactly balanced: the answer is the whole array."""
    rng = random.Random(seed)
    half = drifting(n // 2, seed)
    zeros = n // 2 - half.count(0)  # zeros the second half needs: n // 2 zeros in all
    second = [0] * zeros + [1] * (n // 2 - zeros)
    rng.shuffle(second)
    return half + second


HIDDEN = [
    {"name": "one zero", "args": ([0],), "expect": 0},
    {"name": "one one", "args": ([1],), "expect": 0},
    {"name": "a balanced pair", "args": ([0, 1],), "expect": 2},
    {"name": "two zeros", "args": ([0, 0],), "expect": 0},
    {"name": "all ones", "args": ([1] * 12,), "expect": 0},
    {"name": "the whole array", "args": ([1, 0, 0, 1, 1, 0],), "expect": 6},
    {"name": "the longest starts at index 0", "args": ([0, 0, 1, 1, 1],), "expect": 4},
    {
        "name": "the longest ends at the last index",
        "args": ([1, 1, 1, 1, 0, 1, 0, 0],),
        "expect": 6,
    },
    {"name": "in the middle", "args": ([1, 1, 1, 0, 0, 1, 0, 1, 1, 1],), "expect": 6},
    {"name": "alternating", "args": ([0, 1] * 15,), "expect": 30},
    {"name": "one value breaks the balance", "args": ([0, 1, 0, 1, 1, 0, 0],), "expect": 6},
    {"name": "zeros then ones", "args": ([0] * 7 + [1] * 4,), "expect": 8},
    {"name": "30,000 values, mostly 1s", "args": (drifting(30_000, 102),), "limit_ms": 500},
    {
        "name": "30,000 values, the whole array balanced",
        "args": (up_then_down(30_000, 103),),
        "expect": 30_000,
        "limit_ms": 500,
    },
]


def brute(nums):
    best = 0
    for i in range(len(nums)):
        ones = zeros = 0
        for j in range(i, len(nums)):
            if nums[j] == 1:
                ones += 1
            else:
                zeros += 1
            if ones == zeros:
                best = max(best, j - i + 1)
    return best


def naive(nums):
    """The O(n²) approach the large tests must reject: running balances, but the last index with
    the same balance is found by searching a list (in C, with list.index) instead of a dict."""
    balances = [0]
    for x in nums:
        balances.append(balances[-1] + (1 if x == 1 else -1))
    backwards = balances[::-1]
    best = 0
    for i, b in enumerate(balances):
        last = len(balances) - 1 - backwards.index(b)
        best = max(best, last - i)
    return best


def random_cases(rng: random.Random):
    for _ in range(300):
        yield ([rng.randint(0, 1) for _ in range(rng.randint(1, 14))],)
