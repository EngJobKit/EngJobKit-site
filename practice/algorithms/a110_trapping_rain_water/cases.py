"""Tests for Trapping Rain Water. Expected outputs come from solution.py, checked against brute(),
which scans both ways from every bar."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 0, 1, 0, 4, 1, 2],), "expect": 9},
    {"name": "Example 2", "args": ([1, 2, 3, 2, 1],), "expect": 0},
    {"name": "Example 3", "args": ([4, 1, 3, 1, 5],), "expect": 7},
]


def random_bars(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(0, 999) for _ in range(n)]


def valley(n: int) -> list[int]:
    """A V: every bar but the two ends holds water, up to the lower end."""
    return [abs(i - n // 2) for i in range(n)]


HIDDEN = [
    {"name": "one bar", "args": ([5],), "expect": 0},
    {"name": "two bars", "args": ([3, 7],), "expect": 0},
    {"name": "all empty", "args": ([0, 0, 0, 0],), "expect": 0},
    {"name": "one gap between equal walls", "args": ([2, 0, 2],), "expect": 2},
    {"name": "rising", "args": ([0, 1, 2, 3, 4],), "expect": 0},
    {"name": "falling", "args": ([4, 3, 2, 1, 0],), "expect": 0},
    {"name": "flat", "args": ([3, 3, 3, 3],), "expect": 0},
    {"name": "a bump under the water", "args": ([5, 0, 3, 0, 5],), "expect": 12},
    {"name": "the tallest bar in the middle", "args": ([2, 0, 1, 6, 1, 0, 3],), "expect": 8},
    {"name": "two puddles at different levels", "args": ([1, 0, 1, 0, 0, 3, 0, 2],), "expect": 5},
    {"name": "a lower wall at the far end", "args": ([6, 0, 0, 0, 0, 1],), "expect": 4},
    {"name": "a 301-bar valley", "args": (valley(301),), "expect": 150 * 150},
    {
        "name": "20,000 random bars",
        "args": (random_bars(20_000, 110),),
        "limit_ms": 500,
    },
    {
        "name": "the most water there can be",
        "args": ([100_000] + [0] * 19_998 + [100_000],),
        "expect": 1_999_800_000,
        "limit_ms": 500,
    },
]


def brute(height):
    water = 0
    for i in range(len(height)):
        left = max(height[: i + 1])
        right = max(height[i:])
        water += min(left, right) - height[i]
    return water


def random_cases(rng: random.Random):
    for _ in range(400):
        top = rng.choice([2, 5, 20])  # a small range makes plateaus and equal walls
        yield ([rng.randint(0, top) for _ in range(rng.randint(1, 12))],)
