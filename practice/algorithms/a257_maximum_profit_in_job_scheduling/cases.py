"""Tests for Maximum Profit in Job Scheduling. Expected outputs come from solution.py, checked
against brute().

The time-limited tests reject the O(n^2) DP that scans back through the earlier jobs for the
last one that fits (naive() below): their jobs are long, so the scan goes back a long way for
every job. Each input stays under 100 KB of JSON, which caps n near 8,000 with small numbers."""

import random
from itertools import combinations

SHOWN = [
    {
        "name": "Example 1",
        "args": ([1, 3, 4, 6, 1], [4, 6, 7, 9, 2], [30, 50, 20, 40, 10]),
        "expect": 100,
    },
    {"name": "Example 2", "args": ([1, 1, 3, 5], [9, 3, 5, 7], [100, 30, 30, 30]), "expect": 100},
    {"name": "Example 3", "args": ([1, 2, 3], [3, 4, 5], [5, 6, 5]), "expect": 10},
]


def overlapping(seed: int, n: int):
    """n jobs that all contain the time 500: any two overlap, and every job is long."""
    rng = random.Random(seed)
    starts = [rng.randint(1, 499) for _ in range(n)]
    ends = [rng.randint(501, 999) for _ in range(n)]
    return starts, ends, [rng.randint(1, 99) for _ in range(n)]


def long_jobs(seed: int, n: int):
    """n jobs starting between times 1 and 7,500, each 2,000 to 5,000 long (ending by 9,999)."""
    rng = random.Random(seed)
    starts, ends = [], []
    for _ in range(n):
        start = rng.randint(1, 7500)
        starts.append(start)
        ends.append(min(9999, start + rng.randint(2000, 5000)))
    return starts, ends, [rng.randint(1, 99) for _ in range(n)]


HIDDEN = [
    {"name": "one job", "args": ([5], [8], [42]), "expect": 42},
    {"name": "two jobs that touch", "args": ([1, 4], [4, 6], [7, 8]), "expect": 15},
    {"name": "two jobs overlapping by one", "args": ([1, 3], [4, 6], [7, 8]), "expect": 8},
    {"name": "the same job twice", "args": ([2, 2], [6, 6], [9, 9]), "expect": 9},
    {
        "name": "earliest end first is wrong",
        "args": ([1, 1, 3], [2, 10, 4], [1, 100, 1]),
        "expect": 100,
    },
    {
        "name": "a chain of touching jobs",
        "args": ([1, 2, 3, 4, 5], [2, 3, 4, 5, 6], [1, 2, 3, 4, 5]),
        "expect": 15,
    },
    {
        "name": "jobs given in no particular order",
        "args": ([6, 1, 4, 3, 1], [9, 4, 7, 6, 2], [40, 30, 20, 50, 10]),
        "expect": 100,
    },
    {
        "name": "short jobs inside a long one",
        "args": ([1, 2, 4, 6], [10, 4, 6, 9], [50, 20, 20, 20]),
        "expect": 60,
    },
    {
        "name": "times near 10^9",
        "args": (
            [1, 999_999_990, 500_000_000],
            [999_999_990, 1_000_000_000, 999_999_995],
            [3, 4, 6],
        ),
        "expect": 7,
    },
    {
        "name": "every job at the same time",
        "args": ([3, 3, 3, 3], [7, 7, 7, 7], [5, 9, 2, 9]),
        "expect": 9,
    },
    {
        "name": "twelve jobs",
        "args": (
            [1, 2, 3, 3, 5, 6, 7, 8, 8, 10, 11, 12],
            [4, 5, 6, 9, 8, 10, 9, 12, 13, 14, 15, 13],
            [8, 6, 9, 15, 7, 6, 4, 10, 12, 5, 8, 2],
        ),
    },
    {"name": "8,500 jobs that all overlap", "args": overlapping(7, 8500), "limit_ms": 500},
    {"name": "7,000 long jobs", "args": long_jobs(77, 7000), "limit_ms": 500},
]


def brute(startTime, endTime, profit):
    """Try every set of jobs and keep the best one with no two overlapping (small n only)."""
    jobs = list(zip(startTime, endTime, profit, strict=True))
    best = 0
    for size in range(1, len(jobs) + 1):
        for chosen in combinations(jobs, size):
            if all(a[1] <= b[0] or b[1] <= a[0] for a, b in combinations(chosen, 2)):
                best = max(best, sum(job[2] for job in chosen))
    return best


def naive(startTime, endTime, profit):
    """The O(n^2) DP: sort by end, and scan back for the last job that ends by each start."""
    jobs = sorted(zip(endTime, startTime, profit, strict=True))
    best = [0] * (len(jobs) + 1)
    for i, (_, start, gain) in enumerate(jobs):
        k = i
        while k > 0 and jobs[k - 1][0] > start:
            k -= 1
        best[i + 1] = max(best[i], best[k] + gain)
    return best[-1]


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 10)
        starts = [rng.randint(1, 12) for _ in range(n)]
        ends = [s + rng.randint(1, 6) for s in starts]
        yield starts, ends, [rng.randint(1, 20) for _ in range(n)]
