"""Tests for Min Cost to Connect All Points. Expected outputs come from solution.py, checked
against brute() (Kruskal's algorithm on all the pairs, with union-find) on every case and on
random ones.

The time-limited tests have 1,000 points, the largest size. naive() below is Prim's rule applied
literally: at every step it rescans all (inside, outside) pairs for the cheapest link, O(n^3), and
takes many seconds. Prim's with an array of costs, O(n^2), takes about 50 ms in Python, which is
why the limit is 1,000 ms rather than the usual 500. Kruskal's on all 500,000 pairs and Prim's
with a heap, both O(n^2 log n), pass: they are reasonable answers, just not the best for a dense
graph."""

import random


def random_points(n, lo, hi, seed):
    rng = random.Random(seed)
    seen = set()
    while len(seen) < n:
        seen.add((rng.randint(lo, hi), rng.randint(lo, hi)))
    out = [list(p) for p in seen]
    rng.shuffle(out)
    return out


def lattice(rows, cols, step, seed):
    """A rows x cols lattice of points `step` apart, in shuffled order: every link to a neighbour
    costs the same, so ties are everywhere."""
    pts = [[c * step - 10**6, r * step - 10**6] for r in range(rows) for c in range(cols)]
    random.Random(seed).shuffle(pts)
    return pts


def clusters(seed):
    """Four tight groups of 5 points, far apart."""
    rng = random.Random(seed)
    out = []
    for cx, cy in ((-900_000, -900_000), (900_000, -900_000), (0, 0), (-900_000, 900_000)):
        group = set()
        while len(group) < 5:
            group.add((cx + rng.randint(-20, 20), cy + rng.randint(-20, 20)))
        out += [list(p) for p in sorted(group)]
    rng.shuffle(out)
    return out


SHOWN = [
    {"name": "Example 1", "args": ([[1, 1], [4, 2], [1, 5], [6, 6]],), "expect": 14},
    {"name": "Example 2", "args": ([[-3, 2], [0, 2], [4, 2], [5, 2]],), "expect": 8},
    {"name": "Example 3", "args": ([[5, 5]],), "expect": 0},
]

HIDDEN = [
    {
        "name": "two opposite corners",
        "args": ([[-1_000_000, -1_000_000], [1_000_000, 1_000_000]],),
        "expect": 4_000_000,
    },
    {
        "name": "a vertical line, out of order",
        "args": ([[7, 10], [7, -4], [7, 3], [7, 0], [7, 25]],),
        "expect": 29,
    },
    {"name": "a 4 x 4 lattice", "args": (lattice(4, 4, 1, 1),), "expect": 15},
    {
        "name": "the cheapest pair is the last two points",
        "args": ([[0, 0], [10, 0], [0, 10], [10, 10], [5, 5], [5, 6]],),
    },
    {
        "name": "a diagonal staircase",
        "args": ([[k, k] for k in range(8)],),
        "expect": 14,
    },
    {"name": "four far-apart clusters", "args": (clusters(2),)},
    {"name": "negative coordinates only", "args": (random_points(12, -50, -1, 3),)},
    {"name": "30 points, small coordinates", "args": (random_points(30, 0, 20, 4),)},
    {"name": "150 points, full range", "args": (random_points(150, -(10**6), 10**6, 5),)},
    {
        "name": "1,000 random points",
        "args": (random_points(1000, -(10**6), 10**6, 6),),
        "limit_ms": 1000,
    },
    {
        "name": "a 25 x 40 lattice, all ties",
        "args": (lattice(25, 40, 50_000, 7),),
        "expect": 999 * 50_000,
        "limit_ms": 1000,
    },
]


def manhattan(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def brute(points):
    """Kruskal's algorithm: every pair sorted by cost; keep a pair when its points are not yet
    connected (union-find)."""
    n = len(points)
    edges = sorted(
        (manhattan(points[i], points[j]), i, j) for i in range(n) for j in range(i + 1, n)
    )
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    total = 0
    for cost, i, j in edges:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj
            total += cost
    return total


def naive(points):
    """Prim's rule without remembering anything: at every step, scan all (inside, outside)
    pairs for the cheapest link. Correct, but O(n^3)."""
    tree, outside, total = [points[0]], list(points[1:]), 0
    while outside:
        cost, i = min((manhattan(p, q), i) for p in tree for i, q in enumerate(outside))
        total += cost
        tree.append(outside.pop(i))
    return total


def random_cases(rng: random.Random):
    for _ in range(250):
        n = rng.randint(1, 9)
        span = rng.choice((3, 10, 1000))
        yield (random_points(n, -span, span, rng.randrange(10**9)),)
