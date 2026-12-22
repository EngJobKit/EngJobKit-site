"""Tests for Redundant Connection. Expected outputs come from solution.py, checked against
brute(), which unplugs each cable in turn."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ([[3, 1], [2, 5], [1, 4], [5, 1], [4, 3], [2, 6]],),
        "expect": [4, 3],
    },
    {"name": "Example 2", "args": ([[1, 2], [3, 4], [2, 3], [4, 1]],), "expect": [4, 1]},
    {"name": "Example 3", "args": ([[2, 1], [1, 3], [3, 2], [3, 4], [4, 5]],), "expect": [3, 2]},
]


def chain(n: int, close_at: int, seed: int) -> list[list[int]]:
    """The path 1-2-...-n, laid end to end, with an extra cable from computer close_at back to
    computer 1 as soon as the path reaches it. Each cable's ends come in a random order, so
    searching from a fixed end of each new cable walks half of the path so far on average."""
    rng = random.Random(seed)
    edges = []
    for i in range(1, n):
        edges.append([i, i + 1] if rng.random() < 0.5 else [i + 1, i])
        if i + 1 == close_at:
            edges.append([close_at, 1])
    return edges


def star(n: int) -> list[list[int]]:
    """Every cable starts at computer 1, except the last, which closes a loop. Union-find without
    union by size or path compression can build a chain n long here and walk it for every cable."""
    return [[1, i] for i in range(2, n + 1)] + [[2, n]]


HIDDEN = [
    {"name": "the smallest loop", "args": ([[2, 3], [3, 1], [1, 2]],), "expect": [1, 2]},
    {
        "name": "one loop through every computer",
        "args": ([[5, 1], [2, 4], [4, 5], [3, 2], [1, 3]],),
        "expect": [1, 3],
    },
    {
        "name": "the loop closes early, then a long tail",
        "args": ([[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 6], [6, 7]],),
        "expect": [3, 1],
    },
    {
        "name": "the loop is far from computer 1",
        "args": ([[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 4]],),
        "expect": [6, 4],
    },
    {
        "name": "a star with one extra cable",
        "args": ([[1, 2], [1, 3], [1, 4], [4, 2], [1, 5]],),
        "expect": [4, 2],
    },
    {
        "name": "separate groups join before the loop closes",
        "args": ([[1, 2], [3, 4], [5, 6], [6, 3], [4, 1], [2, 5]],),
        "expect": [2, 5],
    },
    {
        "name": "a loop's cable, then cables joining other groups",
        "args": ([[6, 7], [1, 2], [2, 3], [3, 4], [4, 1], [5, 6], [4, 5]],),
        "expect": [4, 1],
    },
    {
        "name": "the larger number comes first",
        "args": ([[4, 3], [3, 2], [4, 2], [2, 1]],),
        "expect": [4, 2],
    },
    {
        "name": "both ends have been seen, but in different groups",
        "args": ([[1, 2], [3, 4], [2, 4], [1, 5], [5, 3]],),
        "expect": [5, 3],
    },
    {
        "name": "5,000 computers, the last cable closes the loop",
        "args": (chain(5000, 5000, 51),),
        "expect": [5000, 1],
        "limit_ms": 500,
    },
    {
        "name": "6,000 computers, the loop closes two thirds of the way",
        "args": (chain(6000, 4000, 52),),
        "expect": [4000, 1],
        "limit_ms": 500,
    },
    {
        "name": "5,000 computers around one hub",
        "args": (star(5000),),
        "expect": [2, 5000],
        "limit_ms": 500,
    },
]


def reachable(edges, start):
    neighbours = {}
    for a, b in edges:
        neighbours.setdefault(a, []).append(b)
        neighbours.setdefault(b, []).append(a)
    seen, stack = {start}, [start]
    while stack:
        for y in neighbours.get(stack.pop(), []):
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def brute(edges):
    """Unplug each cable, the last one first, until the rest still joins all n computers."""
    n = len(edges)
    for i in range(n - 1, -1, -1):
        if len(reachable(edges[:i] + edges[i + 1 :], 1)) == n:
            return edges[i]


def naive(edges):
    """The O(n²) approach the large tests must reject: before adding each cable, search from one
    end to see whether the other is already reachable."""
    neighbours = [[] for _ in range(len(edges) + 1)]
    for a, b in edges:
        seen, stack = {a}, [a]
        while stack:
            for y in neighbours[stack.pop()]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        if b in seen:
            return [a, b]
        neighbours[a].append(b)
        neighbours[b].append(a)


def random_cases(rng: random.Random):
    for _ in range(400):
        n = rng.randint(3, 10)
        names = list(range(1, n + 1))
        rng.shuffle(names)
        # A random tree: each computer after the first joins an earlier one.
        pairs = [(names[i], names[rng.randrange(i)]) for i in range(1, n)]
        joined = {frozenset(p) for p in pairs}
        spare = [(a, b) for a in names for b in names if a != b and frozenset((a, b)) not in joined]
        pairs.append(rng.choice(spare))
        rng.shuffle(pairs)
        yield ([list(p) if rng.random() < 0.5 else [p[1], p[0]] for p in pairs],)
