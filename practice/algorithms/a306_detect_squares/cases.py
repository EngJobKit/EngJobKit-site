"""Tests for Detect Squares.

The time-limited test adds 1,500 points in a 31 x 31 corner of the plane, so most points have
many copies and many diagonal partners, then asks 1,500 counts. Brute keeps every copy in a list:
each count walks the list for diagonal partners and calls list.count() twice for each one, about
2 seconds in all. The usual hash map answer, which walks the distinct points as diagonal
partners, takes under a tenth of a second and passes; the reference only walks the query's
column."""

import random


def mixed_calls(n, seed, top, adds=0.6):
    """n random calls with coordinates from 0 to `top`: about 60% adds, the rest counts."""
    rng = random.Random(seed)
    ops = [["DetectSquares"]]
    for _ in range(n):
        point = [rng.randint(0, top), rng.randint(0, top)]
        ops.append(["add" if rng.random() < adds else "count", point])
    return ops


def crowded(seed, adds, counts, top):
    """`adds` points in [0, top] x [0, top], then `counts` counts there."""
    rng = random.Random(seed)
    ops = [["DetectSquares"]]
    ops += [["add", [rng.randint(0, top), rng.randint(0, top)]] for _ in range(adds)]
    ops += [["count", [rng.randint(0, top), rng.randint(0, top)]] for _ in range(counts)]
    return ops


def corners(x, y, d):
    """The three corners of the square with side d whose fourth corner is (x, y), to the upper
    right when d > 0."""
    return [[x + d, y], [x, y + d], [x + d, y + d]]


SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["DetectSquares"],
            ["add", [1, 1]],
            ["add", [1, 4]],
            ["add", [4, 1]],
            ["count", [4, 4]],
            ["count", [4, 5]],
            ["add", [4, 1]],
            ["count", [4, 4]],
        ],
        "expect": [None, None, None, None, 1, 0, None, 2],
    },
    {
        "name": "Example 2",
        "ops": [
            ["DetectSquares"],
            ["add", [0, 0]],
            ["add", [0, 2]],
            ["add", [2, 0]],
            ["add", [4, 0]],
            ["add", [4, 2]],
            ["count", [2, 2]],
            ["count", [0, 2]],
        ],
        "expect": [None, None, None, None, None, None, 2, 0],
    },
]

HIDDEN = [
    {
        "name": "nothing added",
        "ops": [["DetectSquares"], ["count", [3, 3]], ["count", [0, 0]]],
        "expect": [None, 0, 0],
    },
    {
        "name": "one spot, many copies",
        "ops": [
            ["DetectSquares"],
            ["add", [7, 7]],
            ["add", [7, 7]],
            ["add", [7, 7]],
            ["count", [7, 7]],
        ],
        "expect": [None, None, None, None, 0],
    },
    {
        "name": "three corners of a rectangle",
        "ops": [
            ["DetectSquares"],
            ["add", [1, 1]],
            ["add", [4, 1]],
            ["add", [1, 3]],
            ["count", [4, 3]],
            ["count", [1, 4]],
        ],
        "expect": [None, None, None, None, 0, 0],
    },
    {
        "name": "the query at each corner in turn",
        "ops": [["DetectSquares"]]
        + [["add", p] for p in ([10, 10], [10, 15], [15, 10], [15, 15])]
        + [["count", p] for p in ([10, 10], [10, 15], [15, 10], [15, 15])],
        "expect": [None] * 5 + [1, 1, 1, 1],
    },
    {
        "name": "copies multiply",
        "ops": [["DetectSquares"]]
        + [["add", [2, 2]]] * 2
        + [["add", [2, 6]]] * 3
        + [["add", [6, 2]]] * 4
        + [["count", [6, 6]]],
        "expect": [None] * 10 + [24],
    },
    {
        "name": "squares on all four sides",
        "ops": [["DetectSquares"]]
        + [["add", p] for d in (3, -3) for p in corners(50, 50, d)]
        + [["add", p] for p in ([47, 53], [47, 50], [50, 53], [53, 47], [53, 50], [50, 47])]
        + [["count", [50, 50]]],
        "expect": [None] * 13 + [16],
    },
    {
        "name": "the edges of the plane",
        "ops": [
            ["DetectSquares"],
            ["add", [0, 0]],
            ["add", [0, 1000]],
            ["add", [1000, 0]],
            ["count", [1000, 1000]],
            ["count", [0, 0]],
            ["add", [1000, 1000]],
            ["count", [0, 0]],
        ],
        "expect": [None, None, None, None, 1, 0, None, 1],
    },
    {
        "name": "a tilted square doesn't count",
        "ops": [
            ["DetectSquares"],
            ["add", [5, 0]],
            ["add", [10, 5]],
            ["add", [5, 10]],
            ["count", [0, 5]],
        ],
        "expect": [None, None, None, None, 0],
    },
    {
        "name": "a corner stored at the query point",
        "ops": [
            ["DetectSquares"],
            ["add", [3, 3]],
            ["add", [3, 5]],
            ["add", [5, 3]],
            ["add", [5, 5]],
            ["count", [5, 5]],
            ["count", [3, 3]],
        ],
        "expect": [None, None, None, None, None, 1, 1],
    },
    {"name": "300 random calls on a 6 x 6 grid", "ops": mixed_calls(300, 3, 5)},
    {"name": "1,000 random calls on a 40 x 40 grid", "ops": mixed_calls(1000, 4, 39)},
    {"name": "1,000 random calls, anywhere", "ops": mixed_calls(1000, 5, 1000)},
    {
        "name": "1,500 points crowded together, then 1,500 counts",
        "ops": crowded(6, 1500, 1500, 30),
        "limit_ms": 500,
    },
]


def random_cases(rng: random.Random):
    for _ in range(200):
        yield mixed_calls(rng.randint(1, 30), rng.random(), rng.choice((2, 3, 5)))


class Brute:
    """Every copy of every point in a list. A count tries each stored point as the corner
    diagonally opposite the query, and counts the other two corners with list.count()."""

    def __init__(self):
        self.points = []

    def add(self, point):
        self.points.append(tuple(point))

    def count(self, point):
        x, y = point
        total = 0
        for px, py in self.points:
            if px != x and abs(px - x) == abs(py - y):
                total += self.points.count((x, py)) * self.points.count((px, y))
        return total
