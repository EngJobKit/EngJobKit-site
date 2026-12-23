"""Tests for Max Points on a Line. Expected outputs come from solution.py, checked against brute(),
which counts the points on the line through every pair.

The two 500-point tests have a time limit that rejects the O(n^3) approach (naive(): every pair,
then every later point). With n up to 300, as in the usual version of this problem, the gap
between O(n^2) and O(n^3) is too small for a reliable limit in Python, so here n goes up to 500."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ([[1, 0], [0, 2], [2, 1], [3, 2], [4, 3], [2, 4]],),
        "expect": 4,
    },
    {"name": "Example 2", "args": ([[-1, 2], [3, -1], [3, 0], [0, 0], [3, 4]],), "expect": 3},
    {"name": "Example 3", "args": ([[4, 7], [-3, -1]],), "expect": 2},
]


def scattered(n: int, seed: int) -> list[list[int]]:
    """n distinct random points over the whole coordinate range: few three are on a line, so the
    O(n^3) approach can't stop early."""
    rng = random.Random(seed)
    seen: set[tuple[int, int]] = set()
    while len(seen) < n:
        seen.add((rng.randint(-(10**4), 10**4), rng.randint(-(10**4), 10**4)))
    points = [list(p) for p in seen]
    rng.shuffle(points)
    return points


def lines_in_noise(n: int, seed: int) -> list[list[int]]:
    """A slanted line of 41 points (step (37, -23)), a vertical one of 35 and a horizontal one of
    30, hidden among random points and shuffled."""
    rng = random.Random(seed)
    seen: set[tuple[int, int]] = set()
    seen.update((-5000 + 37 * k, 7000 - 23 * k) for k in range(41))
    seen.update((1234, -9000 + 400 * k) for k in range(35))
    seen.update((3000 + 150 * k, -4321) for k in range(30))
    while len(seen) < n:
        seen.add((rng.randint(-(10**4), 10**4), rng.randint(-(10**4), 10**4)))
    points = [list(p) for p in seen]
    rng.shuffle(points)
    return points


def grid(size: int) -> list[list[int]]:
    return [[x, y] for x in range(size) for y in range(size)]


HIDDEN = [
    {"name": "one point", "args": ([[5, -2]],), "expect": 1},
    {"name": "two points", "args": ([[0, 0], [10000, -10000]],), "expect": 2},
    {
        "name": "three on a diagonal, out of order",
        "args": ([[3, 3], [-1, -1], [1, 1]],),
        "expect": 3,
    },
    {
        "name": "all on one line, steps that need reducing",
        "args": ([[0, 0], [2, 4], [3, 6], [-1, -2], [5, 10], [-4, -8]],),
        "expect": 6,
    },
    {
        "name": "a vertical line, listed out of order",
        "args": ([[4, 9], [4, -2], [1, 1], [4, 3], [0, 5], [4, 0]],),
        "expect": 4,
    },
    {
        "name": "a horizontal line, the first point in the middle",
        "args": ([[5, 1], [-3, 1], [0, 1], [2, 7], [9, 1]],),
        "expect": 4,
    },
    {
        "name": "a negative slope, points on both sides of the first",
        "args": ([[0, 1], [-2, 3], [2, -1], [5, -4], [1, 3]],),
        "expect": 4,
    },
    {
        "name": "two lines sharing a point",
        "args": ([[0, 0], [1, 1], [3, 3], [0, 6], [1, 4], [2, 2], [3, 0], [4, -2]],),
        "expect": 5,
    },
    {
        "name": "nearly equal slopes",
        "args": ([[0, 0], [9999, 10000], [10000, 10001], [-9999, -10000]],),
        "expect": 3,
    },
    {
        "name": "the corners of the range",
        "args": (
            [
                [-10000, -10000],
                [10000, 10000],
                [0, 0],
                [10000, -10000],
                [-10000, 10000],
                [5000, -5000],
            ],
        ),
        "expect": 4,
    },
    {"name": "a 5 by 5 grid", "args": (grid(5),), "expect": 5},
    {"name": "60 points, three lines among them", "args": (lines_in_noise(140, 283)[:60],)},
    {"name": "500 scattered points", "args": (scattered(500, 2830),), "limit_ms": 500},
    {
        "name": "500 points, three lines among them",
        "args": (lines_in_noise(500, 2831),),
        "limit_ms": 500,
    },
]


def brute(points):
    """The line through every pair, and a count of the points on it. A point (x, y) is on the
    line through (x1, y1) with step (dx, dy) when (x - x1) * dy - (y - y1) * dx (the cross
    product) is 0."""
    n = len(points)
    best = min(n, 2)
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            dx, dy = points[j][0] - x1, points[j][1] - y1
            on_line = sum(1 for x, y in points if (x - x1) * dy == (y - y1) * dx)
            best = max(best, on_line)
    return best


def naive(points):
    """The O(n^3) approach the time limits reject: for each pair, count the later points on its
    line."""
    n = len(points)
    if n <= 2:
        return n
    best = 2
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            dx, dy = points[j][0] - x1, points[j][1] - y1
            count = 2
            for k in range(j + 1, n):
                if (points[k][0] - x1) * dy == (points[k][1] - y1) * dx:
                    count += 1
            best = max(best, count)
    return best


def random_cases(rng: random.Random):
    for _ in range(200):
        # A small range, so three or more on a line is common.
        span = rng.choice([2, 3, 5])
        cells = [(x, y) for x in range(-span, span + 1) for y in range(-span, span + 1)]
        points = rng.sample(cells, min(len(cells), rng.randint(1, 10)))
        yield ([list(p) for p in points],)
