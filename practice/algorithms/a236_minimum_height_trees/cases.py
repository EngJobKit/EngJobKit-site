"""Tests for Minimum Height Trees. Expected outputs come from solution.py, checked against brute()
(a BFS from every node) on every case and on random ones. The answer may come in any order.

The time-limited tests have 7,000 nodes, where a BFS from every node (brute(), O(n^2)) takes many
seconds and peeling the leaves takes a few milliseconds: a long chain in scrambled label order,
and a random tree that is deep and bushy at once."""

import random


def relabel(n, pairs, rng):
    """Shuffle the labels 1..n-1 (node 0 keeps its label), the edge order and each edge's ends."""
    labels = [0, *rng.sample(range(1, n), n - 1)]
    edges = [
        [labels[a], labels[b]] if rng.random() < 0.5 else [labels[b], labels[a]] for a, b in pairs
    ]
    rng.shuffle(edges)
    return edges


def chain(n, seed):
    rng = random.Random(seed)
    return relabel(n, [(i - 1, i) for i in range(1, n)], rng)


def random_tree(n, seed, reach=None):
    """Each node joins a random earlier one; with `reach`, one of the last `reach` nodes, which
    makes the tree deep."""
    rng = random.Random(seed)
    lo = (lambda i: 0) if reach is None else (lambda i: max(0, i - reach))
    return relabel(n, [(rng.randint(lo(i), i - 1), i) for i in range(1, n)], rng)


def spider(legs):
    """Node 0 in the middle, with one leg of each given length."""
    edges, nxt = [], 1
    for length in legs:
        prev = 0
        for _ in range(length):
            edges.append([prev, nxt])
            prev, nxt = nxt, nxt + 1
    return nxt, edges


SHOWN = [
    {
        "name": "Example 1",
        "args": (6, [[0, 1], [1, 2], [2, 3], [3, 4], [2, 5]]),
        "expect": [2],
    },
    {"name": "Example 2", "args": (4, [[0, 1], [1, 2], [2, 3]]), "expect": [1, 2]},
    {"name": "Example 3", "args": (1, []), "expect": [0]},
]

HIDDEN = [
    {"name": "two nodes", "args": (2, [[1, 0]]), "expect": [0, 1]},
    {"name": "three nodes in a row", "args": (3, [[2, 0], [0, 1]]), "expect": [0]},
    {
        "name": "a star with the hub last",
        "args": (6, [[0, 5], [1, 5], [5, 2], [3, 5], [5, 4]]),
        "expect": [5],
    },
    {
        "name": "the chain 0-1-2-3-4: peeling one leaf at a time goes wrong",
        "args": (5, [[0, 1], [1, 2], [2, 3], [3, 4]]),
        "expect": [2],
    },
    {"name": "a chain of 10 in scrambled order", "args": (10, chain(10, 1))},
    {"name": "a chain of 11 in scrambled order", "args": (11, chain(11, 2))},
    {"name": "a spider with legs 1, 2 and 6", "args": spider([1, 2, 6])},
    {"name": "a spider with legs 3, 3 and 3", "args": spider([3, 3, 3])},
    {
        "name": "two stars joined by their hubs",
        "args": (8, [[0, 1], [0, 2], [0, 3], [0, 4], [4, 5], [4, 6], [4, 7]]),
        "expect": [0, 4],
    },
    {"name": "60 nodes, random tree", "args": (60, random_tree(60, 3))},
    {"name": "300 nodes, deep random tree", "args": (300, random_tree(300, 4, reach=3))},
    {
        "name": "7,000 nodes in one scrambled chain",
        "args": (7000, chain(7000, 5)),
        "limit_ms": 500,
    },
    {
        "name": "7,000 nodes, deep and bushy random tree",
        "args": (7000, random_tree(7000, 6, reach=40)),
        "limit_ms": 500,
    },
]


def brute(n, edges):
    """A BFS from every node gives its height (the number of levels below it); keep the nodes
    with the smallest height."""
    neighbours = [[] for _ in range(n)]
    for a, b in edges:
        neighbours[a].append(b)
        neighbours[b].append(a)
    heights = []
    for root in range(n):
        seen, level, depth = {root}, [root], -1
        while level:
            depth += 1
            nxt = []
            for x in level:
                for y in neighbours[x]:
                    if y not in seen:
                        seen.add(y)
                        nxt.append(y)
            level = nxt
        heights.append(depth)
    best = min(heights)
    return [v for v in range(n) if heights[v] == best]


def random_cases(rng: random.Random):
    for _ in range(250):
        n = rng.randint(1, 12)
        if n == 1:
            yield (1, [])
            continue
        reach = rng.choice((None, 1, 2, 3))
        yield (n, random_tree(n, rng.randrange(10**9), reach))
