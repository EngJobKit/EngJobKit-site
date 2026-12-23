"""Tests for Find the Highest Altitude. Expected outputs come from solution.py, checked against
brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, -1, 4, -6, 2],), "expect": 6},
    {"name": "Example 2", "args": ([-2, -3, 1],), "expect": 0},
    {"name": "Example 3", "args": ([1, 1, -5, 2, 3, 1],), "expect": 3},
]


def peak_at_the_end(n: int, seed: int) -> list[int]:
    """A random walk, then a final climb of 500 steps that ends above everything before it."""
    rng = random.Random(seed)
    walk = [rng.randint(-100, 100) for _ in range(n - 500)]
    climb = [rng.randint(60, 100) for _ in range(500)]
    altitudes = [0]
    for step in walk:
        altitudes.append(altitudes[-1] + step)
    assert altitudes[-1] + sum(climb) > max(altitudes)  # the last checkpoint is the peak
    return walk + climb


def below_the_start(n: int, seed: int) -> list[int]:
    """A walk that drops at once and then wanders between -2,000 and -1: the answer is the
    starting altitude, 0."""
    rng = random.Random(seed)
    walk, altitude = [], 0
    for _ in range(n):
        step = rng.randint(max(-100, -2000 - altitude), min(100, -1 - altitude))
        walk.append(step)
        altitude += step
    return walk


HIDDEN = [
    {"name": "one step up", "args": ([5],), "expect": 5},
    {"name": "one step down", "args": ([-5],), "expect": 0},
    {"name": "flat trail", "args": ([0, 0, 0],), "expect": 0},
    {"name": "only climbing", "args": ([1, 2, 3, 4],), "expect": 10},
    {"name": "only descending", "args": ([-1, -2, -3],), "expect": 0},
    {"name": "peak at the first checkpoint", "args": ([100, -100, -100, 50],), "expect": 100},
    {"name": "back to the start, then higher", "args": ([2, -2, 3],), "expect": 3},
    {"name": "climbs back to exactly the peak", "args": ([4, -4, 4],), "expect": 4},
    {"name": "deep valley, small final rise", "args": ([-100, -100, 150, 60],), "expect": 10},
    {"name": "extreme gains alternating", "args": ([100, -100] * 10 + [100],), "expect": 100},
    {
        "name": "100 random steps",
        "args": ([rng.randint(-100, 100) for rng in [random.Random(98)] for _ in range(100)],),
    },
    {
        "name": "20,000 steps, peak at the end",
        "args": (peak_at_the_end(20_000, seed=98),),
        "limit_ms": 500,
    },
    {
        "name": "20,000 steps, never above the start",
        "args": (below_the_start(20_000, seed=981),),
        "expect": 0,
        "limit_ms": 500,
    },
]


def brute(gain):
    """List every checkpoint's altitude, then take the largest."""
    altitudes = [0]
    for step in gain:
        altitudes.append(altitudes[-1] + step)
    return max(altitudes)


def naive(gain):
    """The O(n²) approach the large tests must reject: recompute each altitude from scratch
    with sum() over a slice."""
    return max([0] + [sum(gain[: i + 1]) for i in range(len(gain))])


def random_cases(rng: random.Random):
    for _ in range(250):
        top = rng.choice([3, 10, 100])
        yield ([rng.randint(-top, top) for _ in range(rng.randint(1, 12))],)
