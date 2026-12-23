"""Tests for Graph Valid Tree. Expected outputs come from solution.py, checked against brute(),
which searches from node 0 for connectivity and removes each edge in turn to look for loops.

The time-limited tests have exactly n - 1 edges, so the edge count alone doesn't decide them, and
they defeat naive() below: before adding each edge it searches the graph built so far from one
end to see whether the other end is already reachable. Here that end sits in a group of thousands
of nodes, so each search walks the whole group: quadratic, where union-find is near-linear."""

import random


def star(n):
    """Node 0 joined to every other node, hub first in each edge."""
    return [[0, leaf] for leaf in range(1, n)]


def grown_tree(n, seed, loop=False):
    """A random tree whose nodes join one at a time, each to a random earlier node, listed in
    that order with the ends of each edge in random order. The tree is shallow (its depth grows
    like log n). With loop, one edge is dropped and the last edge joins two nodes that are
    already connected, so there are still n - 1 edges but a loop and two pieces."""
    rng = random.Random(seed)
    names = list(range(n))
    rng.shuffle(names)
    edges = []
    for i in range(1, n):
        a, b = names[i], names[rng.randrange(i)]
        edges.append([a, b] if rng.random() < 0.5 else [b, a])
    if loop:
        a = edges.pop(n // 3)[0]  # dropping an edge cuts the tree in two
        # Join a to a node of its own piece that isn't already its neighbor: a loop.
        neighbors = {x: set() for x in names}
        for x, y in edges:
            neighbors[x].add(y)
            neighbors[y].add(x)
        piece, stack = {a}, [a]
        while stack:
            for y in neighbors[stack.pop()] - piece:
                piece.add(y)
                stack.append(y)
        edges.append([a, min(piece - neighbors[a] - {a})])
    return edges


SHOWN = [
    {
        "name": "Example 1",
        "args": (6, [[0, 3], [3, 1], [3, 4], [4, 2], [4, 5]]),
        "expect": True,
    },
    {"name": "Example 2", "args": (5, [[0, 1], [2, 3], [3, 4], [4, 2]]), "expect": False},
    {"name": "Example 3", "args": (4, [[0, 1], [2, 3]]), "expect": False},
]

HIDDEN = [
    {"name": "one node, no edges", "args": (1, []), "expect": True},
    {"name": "two nodes, no edges", "args": (2, []), "expect": False},
    {"name": "two nodes, one edge", "args": (2, [[1, 0]]), "expect": True},
    {
        "name": "a triangle: one edge too many",
        "args": (3, [[0, 1], [1, 2], [2, 0]]),
        "expect": False,
    },
    {
        "name": "n - 1 edges, but a triangle and a lone node",
        "args": (4, [[0, 1], [1, 2], [2, 0]]),
        "expect": False,
    },
    {
        "name": "node 0 alone, a loop among the rest",
        "args": (6, [[1, 2], [2, 3], [3, 4], [4, 5], [5, 1]]),
        "expect": False,
    },
    {
        "name": "a path, larger number first",
        "args": (5, [[4, 3], [3, 2], [2, 1], [1, 0]]),
        "expect": True,
    },
    {
        "name": "a star around the last node",
        "args": (6, [[5, c] for c in range(5)]),
        "expect": True,
    },
    {
        "name": "a tree and a square: right count, wrong shape",
        "args": (7, [[0, 1], [1, 2], [3, 4], [4, 5], [5, 6], [6, 3]]),
        "expect": False,
    },
    {"name": "too few edges, no loop", "args": (5, [[0, 1], [1, 2], [3, 4]]), "expect": False},
    {
        "name": "connected, but one edge too many",
        "args": (4, [[0, 1], [1, 2], [2, 3], [3, 1]]),
        "expect": False,
    },
    {
        "name": "1,000 nodes in one path",
        "args": (1000, [[k, k + 1] for k in range(999)]),
        "expect": True,
    },
    {
        "name": "6,000 nodes around one hub",
        "args": (6000, star(6000)),
        "expect": True,
        "limit_ms": 500,
    },
    {
        "name": "6,000 nodes, grown one at a time",
        "args": (6000, grown_tree(6000, 227)),
        "expect": True,
        "limit_ms": 500,
    },
    {
        "name": "6,000 nodes, n - 1 edges, the last one closes a loop",
        "args": (6000, grown_tree(6000, 228, loop=True)),
        "expect": False,
        "limit_ms": 500,
    },
]


def reachable(n, edges, start, skip=None):
    """The nodes reachable from start, ignoring edge number skip."""
    neighbors = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        if i != skip:
            neighbors[a].append(b)
            neighbors[b].append(a)
    seen, stack = {start}, [start]
    while stack:
        for y in neighbors[stack.pop()]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def brute(n, edges):
    """A tree is connected (a search from 0 reaches every node) and has no loop (removing any
    edge leaves its two ends unconnected)."""
    if len(reachable(n, edges, 0)) != n:
        return False
    return all(b not in reachable(n, edges, a, skip=i) for i, (a, b) in enumerate(edges))


def naive(n, edges):
    """Check the count, then add the edges one at a time, searching from one end to see whether
    the other is already reachable. Correct, but each search can walk the whole graph so far."""
    if len(edges) != n - 1:
        return False
    neighbors = [[] for _ in range(n)]
    for a, b in edges:
        seen, stack = {a}, [a]
        while stack:
            for y in neighbors[stack.pop()]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        if b in seen:
            return False
        neighbors[a].append(b)
        neighbors[b].append(a)
    return True


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 8)
        edges = {frozenset((i, rng.randrange(i))) for i in range(1, n)}  # a random tree
        spare = [
            frozenset((a, b)) for a in range(n) for b in range(a) if frozenset((a, b)) not in edges
        ]
        r = rng.random()
        if r < 0.25 and edges:  # drop an edge: two pieces
            edges.remove(rng.choice(sorted(edges, key=sorted)))
        elif r < 0.5 and spare:  # add an edge: a loop
            edges.add(rng.choice(spare))
        elif r < 0.75 and edges and spare:  # swap one edge for another: a tree or a loop
            edges.remove(rng.choice(sorted(edges, key=sorted)))
            edges.add(rng.choice(spare))
        out = [list(e) for e in sorted(edges, key=sorted)]
        for e in out:
            rng.shuffle(e)
        rng.shuffle(out)
        names = list(range(n))
        rng.shuffle(names)
        yield (n, [[names[a], names[b]] for a, b in out])
