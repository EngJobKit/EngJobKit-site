"""Tests for Container With Most Water. Expected outputs come from solution.py, checked against
brute(), which measures every pair of walls (the O(n²) approach the large tests reject)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 5, 4, 8, 3, 6],), "expect": 20},
    {"name": "Example 2", "args": ([1, 9, 9, 1],), "expect": 9},
    {"name": "Example 3", "args": ([4, 0, 0, 4],), "expect": 12},
]


def random_walls(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(1, 999) for _ in range(n)]


def staircase(n: int) -> list[int]:
    """Walls rising in steps of 100: the best container is in the middle, and the walk moves lo
    nearly every time."""
    return [i // 100 + 1 for i in range(n)]


HIDDEN = [
    {"name": "two walls", "args": ([3, 7],), "expect": 3},
    {"name": "two empty walls", "args": ([0, 0],), "expect": 0},
    {"name": "one wall is empty", "args": ([0, 5, 0],), "expect": 0},
    {"name": "all equal: the ends win", "args": ([4, 4, 4, 4, 4],), "expect": 16},
    {"name": "rising", "args": ([1, 2, 3, 4, 5, 6],), "expect": 9},
    {"name": "falling", "args": ([6, 5, 4, 3, 2, 1],), "expect": 9},
    {"name": "moving the taller wall would miss it", "args": ([1, 8, 6, 9],), "expect": 16},
    {"name": "tall walls in the middle", "args": ([1, 2, 10, 10, 2, 1],), "expect": 10},
    {"name": "a tall wall at each end", "args": ([9, 1, 1, 1, 1, 9],), "expect": 45},
    {"name": "equal ends, better inside", "args": ([2, 9, 1, 1, 9, 2],), "expect": 27},
    {"name": "tallest walls", "args": ([10_000, 1, 10_000],), "expect": 20_000},
    {
        "name": "25,000 random walls",
        "args": (random_walls(25_000, 109),),
        "limit_ms": 500,
    },
    {"name": "24,000 walls in a staircase", "args": (staircase(24_000),), "limit_ms": 500},
]


def brute(height):
    best = 0
    for i in range(len(height)):
        for j in range(i + 1, len(height)):
            best = max(best, min(height[i], height[j]) * (j - i))
    return best


def random_cases(rng: random.Random):
    for _ in range(300):
        top = rng.choice([3, 10, 100])  # a small range makes many equal walls
        yield ([rng.randint(0, top) for _ in range(rng.randint(2, 12))],)
