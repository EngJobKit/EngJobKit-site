"""Tests for Number of Connected Components in an Undirected Graph. Expected outputs come from
solution.py, checked against brute(), which merges sets of nodes edge by edge.

The time-limited tests have components of thousands of nodes. They defeat naive() below, which
searches from every node with a fresh `seen` each time and collects the components it finds in a
set: each search walks a whole component, so the work is the sum of the squares of the component
sizes, while one shared `seen` list makes it linear."""

import random


def grown_tree(names, rng):
    """A random tree on the given nodes: each joins a random earlier one. Shallow, so recursive
    searches stay well inside any stack limit."""
    edges = []
    for i in range(1, len(names)):
        a, b = names[i], names[rng.randrange(i)]
        edges.append([a, b] if rng.random() < 0.5 else [b, a])
    return edges


def pieces(n, sizes, extra, seed):
    """n nodes with shuffled labels: a random tree on each group of the given sizes, `extra`
    more edges inside the groups (loops), and the remaining nodes alone."""
    rng = random.Random(seed)
    names = list(range(n))
    rng.shuffle(names)
    edges, groups, at = [], [], 0
    for size in sizes:
        group = names[at : at + size]
        at += size
        groups.append(group)
        edges += grown_tree(group, rng)
    present = {frozenset(e) for e in edges}
    while extra:
        a, b = rng.sample(rng.choice(groups), 2)
        if frozenset((a, b)) not in present:
            present.add(frozenset((a, b)))
            edges.append([a, b])
            extra -= 1
    rng.shuffle(edges)
    return edges


SHOWN = [
    {"name": "Example 1", "args": (6, [[0, 2], [2, 4], [1, 5]]), "expect": 3},
    {"name": "Example 2", "args": (4, [[0, 1], [1, 2], [2, 3], [3, 0]]), "expect": 1},
    {"name": "Example 3", "args": (3, []), "expect": 3},
]

HIDDEN = [
    {"name": "one node", "args": (1, []), "expect": 1},
    {"name": "two nodes, joined", "args": (2, [[1, 0]]), "expect": 1},
    {"name": "seven nodes, no edges", "args": (7, []), "expect": 7},
    {
        "name": "a path, larger number first",
        "args": (5, [[4, 3], [3, 2], [2, 1], [1, 0]]),
        "expect": 1,
    },
    {"name": "the last node is alone", "args": (5, [[0, 1], [1, 2], [2, 3]]), "expect": 2},
    {"name": "node 0 is alone", "args": (5, [[1, 2], [2, 3], [3, 4]]), "expect": 2},
    {
        "name": "two triangles and a lone node",
        "args": (7, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3]]),
        "expect": 3,
    },
    {"name": "a star", "args": (6, [[3, c] for c in (0, 1, 2, 4, 5)]), "expect": 1},
    {"name": "five pairs", "args": (10, [[2 * k, 2 * k + 1] for k in range(5)]), "expect": 5},
    {
        "name": "the last edge joins two big groups",
        "args": (8, [[0, 1], [1, 2], [2, 3], [4, 5], [5, 6], [6, 7], [3, 4]]),
        "expect": 1,
    },
    {
        "name": "every pair of nodes joined",
        "args": (6, [[a, b] for a in range(6) for b in range(a)]),
        "expect": 1,
    },
    {
        "name": "1,000 nodes in one path",
        "args": (1000, [[k, k + 1] for k in range(999)]),
        "expect": 1,
    },
    {
        "name": "2,000 nodes in 1,000 pairs",
        "args": (2000, pieces(2000, [2] * 1000, 0, 1)),
        "expect": 1000,
    },
    {
        "name": "4,000 nodes in one piece, with loops",
        "args": (4000, pieces(4000, [4000], 1000, 2)),
        "expect": 1,
        "limit_ms": 500,
    },
    {
        "name": "5,000 nodes: three big pieces and 200 alone",
        "args": (5000, pieces(5000, [1600, 1600, 1600], 300, 3)),
        "expect": 203,
        "limit_ms": 500,
    },
]


def brute(n, edges):
    """Start with every node in its own set; for each edge, find the sets of its two ends by
    scanning, and merge them if they differ. The answer is the number of sets left."""
    groups = [{x} for x in range(n)]
    for a, b in edges:
        ga = next(g for g in groups if a in g)
        gb = next(g for g in groups if b in g)
        if ga is not gb:
            ga |= gb
            groups.remove(gb)
    return len(groups)


def naive(n, edges):
    """Search from every node with a fresh seen set and collect the components found. Correct,
    but each search walks its whole component, even when that component was already found."""
    neighbors = [[] for _ in range(n)]
    for a, b in edges:
        neighbors[a].append(b)
        neighbors[b].append(a)
    found = set()
    for start in range(n):
        seen, stack = {start}, [start]
        while stack:
            for y in neighbors[stack.pop()]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        found.add(frozenset(seen))
    return len(found)


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 9)
        possible = [[a, b] for a in range(n) for b in range(a)]
        edges = rng.sample(possible, rng.randint(0, min(len(possible), 10)))
        for e in edges:
            rng.shuffle(e)
        yield (n, edges)
