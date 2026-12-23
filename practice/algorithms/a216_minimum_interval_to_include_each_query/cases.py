"""Tests for Minimum Interval to Include Each Query. Expected outputs come from solution.py,
checked against brute().

The time-limited tests defeat brute(), which checks every interval for every query: 4,000
intervals and 8,000 queries make 32 million checks. Values stay below 1,000 to keep the inputs
small. In the second test, half the queries fall where no interval reaches, so a scan of the
intervals in order of size, stopping at the first that contains the query, still checks all of
them for those queries."""

import random


def random_input(n: int, m: int, seed: int) -> tuple[list[list[int]], list[int]]:
    """n intervals of mixed lengths and m queries, all between 1 and 999."""
    rng = random.Random(seed)
    intervals = []
    for _ in range(n):
        left = rng.randint(1, 950)
        intervals.append([left, left + rng.choice((0, rng.randint(1, 10), rng.randint(1, 49)))])
    return intervals, [rng.randint(1, 999) for _ in range(m)]


def half_uncovered(n: int, m: int, seed: int) -> tuple[list[list[int]], list[int]]:
    """n intervals inside 1..500; half the m queries in 1..500, half beyond every interval."""
    rng = random.Random(seed)
    intervals = []
    for _ in range(n):
        left = rng.randint(1, 450)
        intervals.append([left, left + rng.randint(0, 50)])
    queries = [rng.randint(1, 500) for _ in range(m // 2)]
    queries += [rng.randint(501, 999) for _ in range(m - m // 2)]
    rng.shuffle(queries)
    return intervals, queries


SHOWN = [
    {
        "name": "Example 1",
        "args": ([[2, 5], [3, 4], [6, 9], [1, 10]], [3, 5, 7, 11]),
        "expect": [2, 4, 4, -1],
    },
    {"name": "Example 2", "args": ([[5, 5], [1, 8], [4, 6]], [5, 2, 6, 5]), "expect": [1, 8, 3, 1]},
    {"name": "Example 3", "args": ([[10, 20]], [9, 10, 20, 21]), "expect": [-1, 11, 11, -1]},
]

HIDDEN = [
    {"name": "one interval, one query inside", "args": ([[1, 1]], [1]), "expect": [1]},
    {"name": "one interval, one query outside", "args": ([[4, 7]], [8]), "expect": [-1]},
    {"name": "no query is covered", "args": ([[5, 6], [8, 9]], [1, 7, 10]), "expect": [-1, -1, -1]},
    {
        "name": "nested intervals",
        "args": ([[1, 100], [10, 90], [40, 60], [50, 50]], [50, 45, 20, 95, 101]),
        "expect": [1, 21, 81, 100, -1],
    },
    {
        "name": "the smallest has ended, a bigger one hasn't",
        "args": ([[1, 3], [1, 20], [2, 9]], [10, 3, 4]),
        "expect": [20, 3, 8],
    },
    {
        "name": "equal sizes",
        "args": ([[1, 4], [3, 6], [5, 8]], [4, 5, 2, 7]),
        "expect": [4, 4, 4, 4],
    },
    {"name": "duplicate intervals", "args": ([[2, 3], [2, 3], [2, 3]], [2, 3, 4])},
    {"name": "the same query many times", "args": ([[3, 9], [5, 6]], [5, 5, 5, 5])},
    {"name": "queries in decreasing order", "args": ([[1, 2], [2, 6], [5, 9]], [9, 7, 5, 3, 1])},
    {
        "name": "the largest values",
        "args": ([[1, 10_000_000], [9_999_999, 10_000_000]], [1, 10_000_000, 5_000_000]),
        "expect": [10_000_000, 2, 10_000_000],
    },
    {"name": "touching at an end", "args": ([[1, 5], [5, 9]], [5, 4, 6])},
    {
        "name": "4,000 intervals, 8,000 queries",
        "args": random_input(4_000, 8_000, 216),
        "limit_ms": 400,
    },
    {
        "name": "half the queries uncovered",
        "args": half_uncovered(4_000, 8_000, 217),
        "limit_ms": 400,
    },
]


def brute(intervals, queries):
    """Check every interval for every query. O(n · q), the approach the large tests reject."""
    return [
        min((right - left + 1 for left, right in intervals if left <= q <= right), default=-1)
        for q in queries
    ]


def random_cases(rng: random.Random):
    for _ in range(300):
        intervals = []
        for _ in range(rng.randint(1, 7)):
            left = rng.randint(1, 15)
            intervals.append([left, left + rng.randint(0, 6)])
        queries = [rng.randint(1, 22) for _ in range(rng.randint(1, 7))]
        yield (intervals, queries)
