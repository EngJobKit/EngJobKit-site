"""Tests for K Closest Points to Origin. The points may come back in any order ("compare":
"unordered"). Every case has a unique answer: the k-th closest point is strictly closer than the
next one. Expected outputs come from solution.py, checked against brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([[1, 3], [-2, 2], [4, -1]], 1), "expect": [[-2, 2]]},
    {
        "name": "Example 2",
        "args": ([[3, 3], [5, -1], [-2, 4], [0, 1]], 2),
        "expect": [[0, 1], [3, 3]],
    },
    {
        "name": "Example 3",
        "args": ([[-5, 0], [0, 5], [3, 4], [6, 1]], 3),
        "expect": [[-5, 0], [0, 5], [3, 4]],
    },
]


def dist(p: list[int]) -> int:
    return p[0] * p[0] + p[1] * p[1]


def unique_cut(points: list[list[int]], target: int) -> int:
    """The k nearest to target where the k-th and (k+1)-th distances differ (or k = n)."""
    ds = sorted(dist(p) for p in points)
    n = len(points)
    for delta in range(n):
        for k in (target - delta, target + delta):
            if 1 <= k < n and ds[k - 1] < ds[k]:
                return k
    return n


def random_points(n: int, bound: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    return [[rng.randint(-bound, bound), rng.randint(-bound, bound)] for _ in range(n)]


def with_cut(points: list[list[int]], target: int) -> tuple[list[list[int]], int]:
    return points, unique_cut(points, target)


def farthest_first(n: int, seed: int) -> list[list[int]]:
    """Points from farthest to closest: every point beats the farthest of those kept so far, so
    a solution that rescans its kept points for the farthest does it on every step."""
    return sorted(random_points(n, 99, seed), key=dist, reverse=True)


HIDDEN = [
    {"name": "one point", "args": ([[7, -7]], 1), "expect": [[7, -7]]},
    {"name": "k is every point", "args": ([[1, 1], [-1, -1], [2, 0]], 3)},
    {"name": "the origin itself", "args": ([[5, 5], [0, 0], [1, 1]], 1), "expect": [[0, 0]]},
    {
        "name": "a repeated point counts twice",
        "args": ([[2, 2], [9, 9], [2, 2]], 2),
        "expect": [[2, 2], [2, 2]],
    },
    {"name": "negative coordinates", "args": ([[-3, -4], [-1, -1], [-6, -8]], 2)},
    {"name": "a tie inside the answer", "args": ([[6, 1], [-5, 0], [0, 5]], 2)},
    {
        "name": "extreme coordinates",
        "args": ([[10_000, 10_000], [-10_000, -10_000], [10_000, -9_999]], 1),
        "expect": [[10_000, -9_999]],
    },
    {"name": "the closest point comes last", "args": ([[9, 9], [7, 7], [5, 5], [3, 3], [1, 1]], 1)},
    {"name": "points on the axes", "args": ([[0, 4], [-3, 0], [0, -2], [5, 0], [0, 1]], 3)},
    {"name": "200 points", "args": with_cut(random_points(200, 10_000, 5), 37)},
    {"name": "300 points on a small grid", "args": with_cut(random_points(300, 9, 6), 150)},
    {
        "name": "10,000 random points, k about 5,000",
        "args": with_cut(random_points(10_000, 99, 3), 5_000),
        "limit_ms": 500,
    },
    {
        "name": "10,000 points, farthest first",
        "args": with_cut(farthest_first(10_000, 4), 5_000),
        "limit_ms": 500,
    },
]


def brute(points, k):
    return sorted(points, key=dist)[:k]


def naive(points, k):
    """Keep the k closest in a plain list and rescan it for the farthest after every
    replacement: O(n·k). The large tests must reject it."""
    best = [list(p) for p in points[:k]]
    far = max(range(k), key=lambda i: dist(best[i]))
    for p in points[k:]:
        if dist(p) < dist(best[far]):
            best[far] = p
            far = max(range(k), key=lambda i: dist(best[i]))
    return best


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 10)
        points = [[rng.randint(-5, 5), rng.randint(-5, 5)] for _ in range(n)]
        ds = sorted(dist(p) for p in points)
        cuts = [k for k in range(1, n) if ds[k - 1] < ds[k]] + [n]
        yield (points, rng.choice(cuts))
