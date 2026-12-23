"""Tests for Two Sum II. Expected outputs come from solution.py, checked against brute().

Binary search for each partner (O(n log n)) and the Two Sum hash map (O(n) space) both finish
inside the time limits: only the O(n²) pair loop is rejected."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 3, 4, 7, 9], 11), "expect": [3, 4]},
    {"name": "Example 2", "args": ([-4, -1, 0, 5], -5), "expect": [1, 2]},
    {"name": "Example 3", "args": ([2, 2, 5], 4), "expect": [1, 2]},
]


def count_pairs(numbers: list[int], target: int) -> int:
    counts: dict[int, int] = {}
    pairs = 0
    for x in numbers:
        pairs += counts.get(target - x, 0)
        counts[x] = counts.get(x, 0) + 1
    return pairs


def answer_at_the_end(n: int, seed: int) -> tuple[list[int], int]:
    """n - 2 even numbers (repeats allowed), then two odd ones. Two evens can't reach the target
    and an even plus an odd is odd, so the only pair is the last two: checking pairs from the
    front takes all n²/2 steps, and lo walks the whole array."""
    rng = random.Random(seed)
    evens = sorted(2 * rng.randint(-5000, 4999) for _ in range(n - 2))
    return evens + [10_001, 10_003], 20_004


def one_odd(n: int, seed: int) -> tuple[list[int], int]:
    """Even numbers and one odd number near the end, 7,777. The target is odd, so every pair that
    reaches it uses the 7,777, and its partner is an even value that appears once, about a third
    of the way in."""
    rng = random.Random(seed)
    partner = -3_334
    evens = [2 * rng.randint(-5000, 4999) for _ in range(n - 2)]
    evens = [x if x != partner else x + 2 for x in evens]
    return sorted([*evens, partner, 7_777]), partner + 7_777


def unique_pair(rng: random.Random, n: int, low: int, high: int) -> tuple[list[int], int]:
    """n sorted numbers in [low, high] where exactly one pair of positions sums to the target."""
    while True:
        numbers = sorted(rng.randint(low, high) for _ in range(n))
        i, j = rng.sample(range(n), 2)
        target = numbers[i] + numbers[j]
        if count_pairs(numbers, target) == 1:
            return numbers, target


HIDDEN = [
    {"name": "smallest input", "args": ([1, 2], 3), "expect": [1, 2]},
    {"name": "two equal values", "args": ([3, 3], 6), "expect": [1, 2]},
    {"name": "answer at both ends", "args": ([1, 4, 5, 6, 20], 21), "expect": [1, 5]},
    {"name": "answer at the start", "args": ([2, 3, 10, 20, 30], 5), "expect": [1, 2]},
    {"name": "answer in the middle", "args": ([-5, -3, 1, 2, 7, 11], 3), "expect": [3, 4]},
    {"name": "two negatives", "args": ([-10, -3, 0, 4], -13), "expect": [1, 2]},
    {"name": "target zero", "args": ([-7, -2, 0, 2, 9], 0), "expect": [2, 4]},
    {"name": "two zeros", "args": ([0, 0, 3, 4], 0), "expect": [1, 2]},
    {"name": "repeats outside the answer", "args": ([1, 1, 1, 6, 8], 14), "expect": [4, 5]},
    {
        "name": "extreme values",
        "args": ([-100_000, -99_999, 99_999, 100_000], 1),
        "expect": [2, 4],
    },
    {"name": "the last two of 20,000", "args": answer_at_the_end(20_000, 108), "limit_ms": 500},
    {"name": "20,000 numbers, one odd", "args": one_odd(20_000, 109), "limit_ms": 500},
]


def brute(numbers, target):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return [i + 1, j + 1]
    return []


def naive(numbers, target):
    """The O(n²) pair search at its fastest in Python: a built-in scan of the rest of the array
    for each number's partner."""
    for i, x in enumerate(numbers):
        if target - x in numbers[i + 1 :]:
            return [i + 1, numbers.index(target - x, i + 1) + 1]
    return []


def random_cases(rng: random.Random):
    for _ in range(300):
        yield unique_pair(rng, rng.randint(2, 12), -20, 20)
