"""Tests for Minimum Number of Arrows to Burst Balloons. Expected outputs come from solution.py,
checked against brute() (every set of arrow positions, so the hidden tests without a time limit
stay small).

The time-limited tests defeat naive(), which shoots at the smallest right end, removes every
balloon that arrow bursts, and repeats: O(n · arrows), which is O(n²) when most balloons need
their own arrow. Large values would make the inputs too big, so the 32-bit extremes are tested
on small inputs instead. They stop at -2^31 + 1: a value of -2^31 would turn the Java and C++
signatures into long."""

import random
from itertools import combinations

LO, HI = -(2**31) + 1, 2**31 - 1  # -2^31 itself would make Java and C++ use long


def far_apart(n: int, seed: int) -> list[list[int]]:
    """n balloons that don't touch: n arrows. Shuffled."""
    out = [[3 * i, 3 * i + 1] for i in range(n)]
    random.Random(seed).shuffle(out)
    return out


def touching_chain(n: int, seed: int) -> list[list[int]]:
    """[0, 1], [1, 2], [2, 3], ...: each arrow bursts two touching balloons. Shuffled."""
    out = [[i, i + 1] for i in range(n)]
    random.Random(seed).shuffle(out)
    return out


SHOWN = [
    {"name": "Example 1", "args": ([[1, 4], [3, 7], [6, 9], [8, 12]],), "expect": 2},
    {"name": "Example 2", "args": ([[-3, -1], [4, 5], [0, 2]],), "expect": 3},
    {"name": "Example 3", "args": ([[2, 5], [5, 8], [8, 10]],), "expect": 2},
]

HIDDEN = [
    {"name": "one balloon", "args": ([[0, 1]],), "expect": 1},
    {"name": "the same balloon three times", "args": ([[4, 9], [4, 9], [4, 9]],), "expect": 1},
    {"name": "all share one point", "args": ([[1, 5], [2, 6], [5, 9], [0, 5]],), "expect": 1},
    {
        "name": "a long balloon first in start order",
        "args": ([[1, 10], [2, 3], [4, 5]],),
        "expect": 2,
    },
    {"name": "nested", "args": ([[1, 20], [2, 19], [3, 4], [10, 18]],), "expect": 2},
    {"name": "sorted by end already", "args": ([[1, 2], [2, 3], [4, 6], [5, 7], [8, 9]],)},
    {"name": "negative values", "args": ([[-10, -8], [-9, -2], [-3, 0], [-1, 4]],)},
    {"name": "the widest balloon", "args": ([[LO, HI]],), "expect": 1},
    {"name": "starts at the smallest value", "args": ([[LO, LO + 1]],), "expect": 1},
    {"name": "touching at zero", "args": ([[LO, 0], [0, HI]],), "expect": 1},
    {"name": "far apart at the extremes", "args": ([[HI - 1, HI], [LO, LO + 1]],), "expect": 2},
    {
        "name": "ends that overflow a subtraction",
        "args": ([[HI - 1, HI], [LO, LO + 1], [LO, HI], [0, 1]],),
        "expect": 3,
    },
    {"name": "6,000 balloons far apart", "args": (far_apart(6_000, 217),), "limit_ms": 300},
    {"name": "6,000 touching balloons", "args": (touching_chain(6_000, 218),), "limit_ms": 300},
]


def brute(points):
    """The fewest arrows, trying every set of positions. Some best set uses only right ends:
    an arrow can move right until it reaches the end of a balloon it bursts without losing any."""
    ends = sorted({end for _, end in points})
    for k in range(1, len(ends) + 1):
        for arrows in combinations(ends, k):
            if all(any(start <= x <= end for x in arrows) for start, end in points):
                return k
    return len(ends)


def naive(points):
    """Shoot at the smallest right end, drop the balloons that arrow bursts, repeat."""
    remaining, arrows = list(points), 0
    while remaining:
        x = min(end for _, end in remaining)
        remaining = [b for b in remaining if b[0] > x]
        arrows += 1
    return arrows


def random_cases(rng: random.Random):
    for _ in range(300):
        points = []
        for _ in range(rng.randint(1, 7)):
            start = rng.randint(-8, 8)
            points.append([start, start + rng.randint(1, 6)])
        yield (points,)
