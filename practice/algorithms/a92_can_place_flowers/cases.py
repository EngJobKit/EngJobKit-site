"""Tests for Can Place Flowers. Expected outputs come from solution.py, checked against brute()."""

import random
from functools import cache

SHOWN = [
    {"name": "Example 1", "args": ([0, 0, 1, 0, 0, 0, 1], 2), "expect": True},
    {"name": "Example 2", "args": ([1, 0, 0, 0, 0, 1], 2), "expect": False},
    {"name": "Example 3", "args": ([0, 0], 1), "expect": True},
]


def random_bed(length: int, rng: random.Random, density: float = 0.3) -> list[int]:
    """A valid bed: flowers placed at random, never next to each other."""
    bed = []
    for _ in range(length):
        bed.append(1 if (not bed or bed[-1] == 0) and rng.random() < density else 0)
    return bed


def capacity(bed: list[int]) -> int:
    """How many flowers the greedy walk can add (used to build the large tests)."""
    padded = [0] + bed + [0]
    count, i = 0, 1
    while i <= len(bed):
        if padded[i - 1] == padded[i] == padded[i + 1] == 0:
            padded[i] = 1
            count += 1
        i += 1
    return count


_BUSY = random_bed(20_000, random.Random(92), density=0.2)

HIDDEN = [
    {"name": "plant nothing in a full bed", "args": ([1, 0, 1], 0), "expect": True},
    {"name": "one empty plot", "args": ([0], 1), "expect": True},
    {"name": "one planted plot", "args": ([1], 1), "expect": False},
    {"name": "one plot, plant nothing", "args": ([1], 0), "expect": True},
    {"name": "empty bed of five takes three", "args": ([0, 0, 0, 0, 0], 3), "expect": True},
    {"name": "empty bed of five, not four", "args": ([0, 0, 0, 0, 0], 4), "expect": False},
    {"name": "free plot only at the right edge", "args": ([1, 0, 0], 1), "expect": True},
    {"name": "free plot only at the left edge", "args": ([0, 0, 1], 1), "expect": True},
    {"name": "lone gap between flowers", "args": ([1, 0, 1, 0, 1], 1), "expect": False},
    {"name": "neighbors of a flower are taken", "args": ([0, 1, 0], 1), "expect": False},
    {"name": "three empty between flowers", "args": ([1, 0, 0, 0, 1], 1), "expect": True},
    {"name": "several gaps add up", "args": ([0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0], 4)},
    {"name": "asks for more than fits", "args": ([0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0], 5)},
    {
        "name": "20,000 empty plots, every other one",
        "args": ([0] * 20_000, 10_000),
        "expect": True,
        "limit_ms": 500,
    },
    {
        "name": "20,000 plots, one more than fits",
        "args": (_BUSY, capacity(_BUSY) + 1),
        "expect": False,
        "limit_ms": 500,
    },
]


def brute(flowerbed, n):
    """Try both choices, plant or skip, at every empty plot that allows it, and take the most
    flowers any set of choices plants."""

    @cache
    def most(i: int, left_full: bool) -> int:
        if i == len(flowerbed):
            return 0
        skip = most(i + 1, flowerbed[i] == 1)
        right_full = i + 1 < len(flowerbed) and flowerbed[i + 1] == 1
        if flowerbed[i] == 0 and not left_full and not right_full:
            return max(skip, 1 + most(i + 1, True))
        return skip

    return most(0, False) >= n


def naive(flowerbed, n):
    """The slow approach the large tests must reject: n times, scan from the start for the first
    plot that can take a flower, and plant it. O(n × len(flowerbed))."""
    bed = list(flowerbed)
    for _ in range(n):
        for i in range(len(bed)):
            left_ok = i == 0 or bed[i - 1] == 0
            right_ok = i == len(bed) - 1 or bed[i + 1] == 0
            if bed[i] == 0 and left_ok and right_ok:
                bed[i] = 1
                break
        else:
            return False
    return True


def random_cases(rng: random.Random):
    for _ in range(250):
        bed = random_bed(rng.randint(1, 12), rng, density=rng.choice([0.0, 0.2, 0.5]))
        room = capacity(bed)
        n = rng.choice([room, room + 1, rng.randint(0, len(bed))])
        yield (bed, min(n, len(bed)))
