"""Tests for Successful Pairs of Spells and Potions. Expected outputs come from solution.py,
checked against brute(), which multiplies every spell with every potion. The time-limited tests
must reject naive(), the same O(n * m) count written the way a solver would."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 5, 1], [3, 1, 4, 2, 6], 10), "expect": [1, 4, 0]},
    {"name": "Example 2", "args": ([4, 9], [7, 2, 5], 18), "expect": [2, 3]},
    {
        "name": "Example 3",
        "args": ([100_000, 7], [99_999, 100_000], 10**10),
        "expect": [1, 0],
    },
]


def many(n: int, low: int, high: int, success: int, seed: int) -> tuple[list[int], list[int], int]:
    """n spells and n potions with strengths in [low, high]. success sits near the middle of the
    products, so the counts vary from 0 to n."""
    rng = random.Random(seed)
    spells = [rng.randint(low, high) for _ in range(n)]
    potions = [rng.randint(low, high) for _ in range(n)]
    return spells, potions, success


HIDDEN = [
    {"name": "one pair, exactly success", "args": ([6], [7], 42), "expect": [1]},
    {"name": "one pair, one short", "args": ([6], [7], 43), "expect": [0]},
    {"name": "every pair works", "args": ([3, 1, 2], [5, 4], 1), "expect": [2, 2, 2]},
    {"name": "no pair works", "args": ([3, 1, 2], [5, 4], 16), "expect": [0, 0, 0]},
    {"name": "repeated strengths", "args": ([3, 3, 1], [2, 2, 2, 5], 6), "expect": [4, 4, 0]},
    {"name": "potions in descending order", "args": ([2, 10], [9, 7, 5, 3, 1], 20)},
    {"name": "threshold between potions", "args": ([7], [1, 2, 4, 8, 16], 30), "expect": [2]},
    {"name": "spell alone beats success", "args": ([100_000, 1], [1, 1, 1], 7), "expect": [3, 0]},
    {
        "name": "largest products",
        "args": ([100_000, 99_999, 50_000], [100_000, 99_999, 1], 9_999_800_001),
        "expect": [2, 2, 0],
    },
    {
        "name": "8,000 spells and potions",
        "args": many(8000, 1, 999, 250_000, 147),
        "limit_ms": 500,
    },
    {
        "name": "6,000 spells and potions, products near 10^10",
        "args": many(6000, 90_000, 100_000, 9_500_000_000, 1470),
        "limit_ms": 500,
    },
]


def brute(spells, potions, success):
    result = []
    for s in spells:
        count = 0
        for p in potions:
            if s * p >= success:
                count += 1
        result.append(count)
    return result


def naive(spells, potions, success):
    """The plausible O(n * m) solution, counting with a generator for each spell."""
    return [sum(s * p >= success for p in potions) for s in spells]


def random_cases(rng: random.Random):
    for _ in range(300):
        spells = [rng.randint(1, 12) for _ in range(rng.randint(1, 6))]
        potions = [rng.randint(1, 12) for _ in range(rng.randint(1, 6))]
        yield (spells, potions, rng.randint(1, 150))
