"""Tests for Largest Rectangle in Histogram. Expected outputs come from solution.py, checked
against brute(), which tries every range of bars."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 1, 4, 5, 4, 2],), "expect": 12},
    {"name": "Example 2", "args": ([5, 2, 2, 2, 2],), "expect": 10},
    {"name": "Example 3", "args": ([3, 3, 0, 5],), "expect": 6},
]


def staircase(n: int) -> list[int]:
    """Steps 1, 1, 2, 2, 3, 3, ...: no bar is ever popped until the end, and a scan to the right
    from any bar never meets a shorter one."""
    return [i // 2 + 1 for i in range(n)]


def plateau(n: int) -> list[int]:
    """n equal bars: every scan runs to both ends, and splitting at the lowest bar only ever cuts
    off one bar."""
    return [7] * n


HIDDEN = [
    {"name": "one bar", "args": ([6],), "expect": 6},
    {"name": "one empty place", "args": ([0],), "expect": 0},
    {"name": "all empty", "args": ([0, 0, 0],), "expect": 0},
    {"name": "rising", "args": ([1, 2, 3, 4, 5],), "expect": 9},
    {"name": "falling", "args": ([5, 4, 3, 2, 1],), "expect": 9},
    {"name": "all equal", "args": ([3, 3, 3, 3],), "expect": 12},
    {"name": "a valley between two walls", "args": ([6, 1, 6],), "expect": 6},
    {"name": "the whole width at the lowest height", "args": ([4, 3, 5, 3, 4],), "expect": 15},
    {
        "name": "reaches back past taller bars already popped",
        "args": ([2, 6, 5, 3, 3],),
        "expect": 12,
    },
    {"name": "equal bars with taller ones between", "args": ([3, 5, 3, 6, 3],), "expect": 15},
    {"name": "the best rectangle ends at the last bar", "args": ([1, 0, 4, 6, 5],), "expect": 12},
    {
        "name": "300 random bars",
        "args": ([rng.randint(20, 60) for rng in [random.Random(54)] for _ in range(300)],),
    },
    {"name": "20,000 bars, a rising staircase", "args": (staircase(20_000),), "limit_ms": 500},
    {
        "name": "30,000 equal bars",
        "args": (plateau(30_000),),
        "expect": 210_000,
        "limit_ms": 500,
    },
]


def brute(heights):
    """Every range of bars, with a running minimum."""
    best = 0
    for i in range(len(heights)):
        lowest = heights[i]
        for j in range(i, len(heights)):
            lowest = min(lowest, heights[j])
            best = max(best, lowest * (j - i + 1))
    return best


def naive(heights):
    """An O(n²) approach at its fastest in Python: take the whole range at its lowest bar, then
    split there and do the same on both sides. The scans are built-ins, but on sorted or equal
    bars each split only cuts off one bar."""
    best = 0
    ranges = [(0, len(heights))]
    while ranges:
        start, stop = ranges.pop()
        if start == stop:
            continue
        lowest = min(heights[start:stop])
        best = max(best, lowest * (stop - start))
        split = heights.index(lowest, start, stop)
        ranges += [(start, split), (split + 1, stop)]
    return best


def random_cases(rng: random.Random):
    for _ in range(500):
        n = rng.randint(1, 12)
        top = rng.choice([2, 5, 20])  # a small range makes many equal bars
        yield ([rng.randint(0, top) for _ in range(n)],)
