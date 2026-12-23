"""Tests for Daily Temperatures. Expected outputs come from solution.py, checked against brute(),
which scans forward from every day.

The time-limited tests are the bad case for scanning: no day (or only the last one) is warmer,
so every scan runs to the end of the list, about n²/2 steps."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ([61, 58, 63, 59, 59, 66, 60],),
        "expect": [2, 1, 3, 2, 1, 0, 0],
    },
    {"name": "Example 2", "args": ([55, 50, 45, 60],), "expect": [3, 2, 1, 0]},
    {"name": "Example 3", "args": ([80, 80, 79],), "expect": [0, 0, 0]},
]


def cooling_then_heat(n: int) -> list[int]:
    """n - 1 days that cool slowly from 99 to 30 (with many equal neighbours), then one day at
    100: it is the first warmer day for every other day."""
    return [99 - 69 * i // (n - 2) for i in range(n - 1)] + [100]


HIDDEN = [
    {"name": "one day", "args": ([70],), "expect": [0]},
    {"name": "two days, warmer second", "args": ([30, 31],), "expect": [1, 0]},
    {"name": "two days, colder second", "args": ([31, 30],), "expect": [0, 0]},
    {"name": "all equal", "args": ([65, 65, 65, 65],), "expect": [0, 0, 0, 0]},
    {
        "name": "warming every day",
        "args": ([30, 40, 50, 60, 70, 80, 90, 100],),
        "expect": [1, 1, 1, 1, 1, 1, 1, 0],
    },
    {
        "name": "cooling every day",
        "args": ([100, 90, 80, 70, 60, 50],),
        "expect": [0, 0, 0, 0, 0, 0],
    },
    {
        "name": "the warmest day is last",
        "args": ([50, 40, 45, 41, 42, 100],),
        "expect": [5, 1, 3, 1, 1, 0],
    },
    {"name": "the extremes, alternating", "args": ([100, 30, 100, 30],), "expect": [0, 1, 0, 0]},
    {"name": "equal days wait together", "args": ([70, 70, 70, 71],), "expect": [3, 2, 1, 0]},
    {
        "name": "a valley: an equal day doesn't count",
        "args": ([60, 50, 40, 50, 60, 70],),
        "expect": [5, 3, 1, 1, 1, 0],
    },
    {
        "name": "300 random days",
        "args": ([rng.randint(30, 100) for rng in [random.Random(128)] for _ in range(300)],),
    },
    {"name": "16,000 equal days", "args": ([50] * 16_000,), "limit_ms": 500},
    {
        "name": "10,000 days cooling slowly, then a hot one",
        "args": (cooling_then_heat(10_000),),
        "limit_ms": 500,
    },
]


def brute(temperatures):
    """Scan forward from every day."""
    n = len(temperatures)
    answer = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if temperatures[j] > temperatures[i]:
                answer[i] = j - i
                break
    return answer


def naive(temperatures):
    """The same O(n²) scan at its fastest in Python: next() over a generator."""
    n = len(temperatures)
    return [
        next((j - i for j in range(i + 1, n) if temperatures[j] > t), 0)
        for i, t in enumerate(temperatures)
    ]


def random_cases(rng: random.Random):
    for _ in range(400):
        n = rng.randint(1, 12)
        low = rng.choice([30, 60, 95])  # a narrow range makes many equal days
        yield ([rng.randint(low, min(100, low + rng.choice([3, 10, 70]))) for _ in range(n)],)
