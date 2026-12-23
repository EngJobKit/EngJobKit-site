"""Tests for Kth Largest Element in a Stream. Expected results come from solution.py, checked
against Brute, which sorts everything seen so far on every add."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["KthLargest", 3, [7, 2, 9, 4]],
            ["add", 5],
            ["add", 1],
            ["add", 10],
            ["add", 8],
            ["add", 7],
        ],
        "expect": [None, 5, 5, 7, 8, 8],
    },
    {
        "name": "Example 2",
        "ops": [["KthLargest", 2, [6]], ["add", 3], ["add", 3], ["add", 8]],
        "expect": [None, 3, 3, 6],
    },
    {
        "name": "Example 3",
        "ops": [["KthLargest", 1, []], ["add", -4], ["add", -9], ["add", 0]],
        "expect": [None, -4, -4, 0],
    },
]


def calls(k: int, nums: list[int], adds: list[int]) -> list:
    return [["KthLargest", k, nums]] + [["add", v] for v in adds]


def random_stream(seed: float, top: int = 20) -> list:
    """A random k, between k - 1 and k + 8 starting values, then up to 20 adds."""
    rng = random.Random(seed)
    k = rng.randint(1, 6)
    nums = [rng.randint(-top, top) for _ in range(rng.randint(k - 1, k + 8))]
    adds = [rng.randint(-top, top) for _ in range(rng.randint(1, 20))]
    return calls(k, nums, adds)


def random_big(seed: int) -> list:
    rng = random.Random(seed)
    nums = [rng.randint(-5000, 5000) for _ in range(100)]
    return calls(25, nums, [rng.randint(-5000, 5000) for _ in range(300)])


def big_start(n: int, k: int, adds: int) -> list:
    """n starting values, then many adds. Small values keep the test's JSON short."""
    rng = random.Random(297)
    nums = [rng.randint(0, 99) for _ in range(n)]
    return calls(k, nums, [rng.randint(0, 99) for _ in range(adds)])


def rising(k: int, adds: int) -> list:
    """k - 1 starting values, then values that keep rising: each one joins the k largest."""
    rng = random.Random(2970)
    vals, v = [], -9999
    for _ in range(adds):
        v = min(9999, v + rng.randint(0, 20))
        vals.append(v)
    return calls(k, [rng.randint(-10000, -9999) for _ in range(k - 1)], vals)


HIDDEN = [
    {"name": "k = 1: the largest so far", "ops": calls(1, [3, 8, 5], [2, 9, 9, 4, 11])},
    {"name": "the first add completes k values", "ops": calls(4, [5, 1, 3], [2, 6, 0])},
    {"name": "adds below the k-th change nothing", "ops": calls(3, [50, 60, 70], [10, 20, 49])},
    {"name": "all equal", "ops": calls(2, [4, 4, 4], [4, 4])},
    {"name": "the extremes", "ops": calls(2, [-10000, 10000], [-10000, 10000, 0])},
    {"name": "falling adds", "ops": calls(3, [100, 90], [9, 8, 7, 6, 5, 4])},
    {"name": "rising adds", "ops": calls(3, [0, 0], [1, 2, 3, 4, 5, 6])},
    {"name": "ties at the k-th place", "ops": calls(3, [5, 5, 2, 9], [5, 1, 5, 9, 6])},
    {"name": "k larger than every value seen", "ops": calls(5, [3, 1, 4, 1], [5, 9, 2])},
    {"name": "more starting values than k", "ops": calls(2, [1, 9, 3, 7, 5], [6, 8, 2])},
    {"name": "100 random starting values, k = 25, then 300 random adds", "ops": random_big(1)},
    {"name": "k = 100, then 1,000 rising adds", "ops": rising(100, 1_000)},
    {
        "name": "20,000 starting values, k = 10,000, then 3,500 adds",
        "ops": big_start(20_000, 10_000, 3_500),
        "limit_ms": 60,
    },
]


class Brute:
    """Obviously correct: keep everything, and sort it on every add."""

    def __init__(self, k, nums):
        self.k = k
        self.nums = list(nums)

    def add(self, val):
        self.nums.append(val)
        return sorted(self.nums, reverse=True)[self.k - 1]


class Naive:
    """The tempting shortcut: keep the list sorted by sorting it again after each append.
    Python's sort is O(n) on an almost sorted list, but that is still O(n) per add."""

    def __init__(self, k, nums):
        self.k = k
        self.nums = sorted(nums)

    def add(self, val):
        self.nums.append(val)
        self.nums.sort()
        return self.nums[-self.k]


def random_cases(rng: random.Random):
    for _ in range(200):
        yield random_stream(rng.random(), rng.choice([3, 20, 1000]))
