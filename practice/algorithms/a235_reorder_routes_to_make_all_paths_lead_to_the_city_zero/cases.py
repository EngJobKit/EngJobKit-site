"""Tests for Reorder Routes to Make All Paths Lead to the City Zero. Expected outputs come from
solution.py, checked against brute() (for each road, find which end is nearer town 0) on every
case and on random ones.

The time-limited tests defeat naive() below, which grows the set of towns known to reach 0 by
scanning the road list over and over. Each scan can settle as few as one road when the roads are
listed starting from the far end of a long chain, so it makes about n passes: O(n^2), over a
second for 8,000 towns, against a few milliseconds for one breadth-first search."""

import random


def oriented(pairs, rng, p_away=0.5):
    """Each (parent, child) pair becomes a road pointing away from 0 with probability p_away."""
    return [[a, b] if rng.random() < p_away else [b, a] for a, b in pairs]


def random_tree(n, seed, p_away=0.5):
    """A random tree on towns 0..n-1 (each town joins a random earlier one, in shuffled label
    order), roads in random directions and random order."""
    rng = random.Random(seed)
    labels = [0, *rng.sample(range(1, n), n - 1)]
    pairs = [(labels[rng.randrange(i)], labels[i]) for i in range(1, n)]
    roads = oriented(pairs, rng, p_away)
    rng.shuffle(roads)
    return roads


def chain_far_first(n, seed):
    """A chain from town 0 through all n towns in shuffled label order, roads in random
    directions, listed starting from the end farthest from 0."""
    rng = random.Random(seed)
    labels = [0, *rng.sample(range(1, n), n - 1)]
    pairs = [(labels[i - 1], labels[i]) for i in range(1, n)]
    return oriented(pairs, rng)[::-1]


def broom(handle, bristles, seed):
    """A chain of `handle` roads from town 0, then `bristles` towns hanging off its far end.
    Roads in random directions, listed from the far end (bristles first)."""
    rng = random.Random(seed)
    n = handle + bristles + 1
    labels = [0, *rng.sample(range(1, n), n - 1)]
    pairs = [(labels[i - 1], labels[i]) for i in range(1, handle + 1)]
    pairs += [(labels[handle], labels[j]) for j in range(handle + 1, n)]
    return oriented(pairs, rng)[::-1]


SHOWN = [
    {
        "name": "Example 1",
        "args": (6, [[0, 2], [3, 2], [2, 1], [4, 0], [4, 5]]),
        "expect": 3,
    },
    {"name": "Example 2", "args": (4, [[1, 0], [2, 1], [3, 1]]), "expect": 0},
    {"name": "Example 3", "args": (3, [[0, 1], [1, 2]]), "expect": 2},
]

HIDDEN = [
    {"name": "two towns, the road points in", "args": (2, [[1, 0]]), "expect": 0},
    {"name": "two towns, the road points out", "args": (2, [[0, 1]]), "expect": 1},
    {
        "name": "every road leaves town 0",
        "args": (6, [[0, k] for k in range(1, 6)]),
        "expect": 5,
    },
    {
        "name": "every road enters town 0",
        "args": (6, [[k, 0] for k in range(1, 6)]),
        "expect": 0,
    },
    {
        "name": "town 0 is a leaf of a star",
        "args": (6, [[3, 0], [3, 1], [2, 3], [3, 4], [5, 3]]),
        "expect": 2,
    },
    {
        "name": "town 0 in the middle of a chain",
        "args": (7, [[3, 2], [2, 1], [0, 1], [0, 4], [5, 4], [5, 6]]),
        "expect": 3,
    },
    {
        "name": "a deep road points the wrong way",
        "args": (6, [[1, 0], [2, 1], [3, 2], [3, 4], [5, 4]]),
        "expect": 1,
    },
    {
        "name": "bigger numbers nearer town 0",
        "args": (5, [[4, 0], [3, 4], [2, 3], [2, 1]]),
        "expect": 1,
    },
    {"name": "30 towns, random roads", "args": (30, random_tree(30, 1))},
    {"name": "300 towns, all roads pointing out", "args": (300, random_tree(300, 2, 1.0))},
    {"name": "300 towns, all roads pointing in", "args": (300, random_tree(300, 3, 0.0))},
    {
        "name": "8,000 towns in a chain, listed from the far end",
        "args": (8000, chain_far_first(8000, 4)),
        "limit_ms": 500,
    },
    {
        "name": "8,000 towns, a long handle with a broom at the end",
        "args": (8000, broom(6000, 1999, 5)),
        "limit_ms": 500,
    },
]


def brute(n, connections):
    """Find every town's distance from 0, ignoring directions. A road a -> b points away from 0
    exactly when b is farther from 0 than a: count those."""
    neighbours = [[] for _ in range(n)]
    for a, b in connections:
        neighbours[a].append(b)
        neighbours[b].append(a)
    dist = {0: 0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in neighbours[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                stack.append(y)
    return sum(1 for a, b in connections if dist[b] > dist[a])


def naive(n, connections):
    """Scan the road list repeatedly, settling each road once one of its ends is known to reach
    town 0. Correct, but O(n^2) when the roads are listed from the far end."""
    reached, count, remaining = {0}, 0, connections
    while remaining:
        left = []
        for a, b in remaining:
            if b in reached:
                reached.add(a)
            elif a in reached:
                reached.add(b)
                count += 1
            else:
                left.append((a, b))
        remaining = left
    return count


def random_cases(rng: random.Random):
    for _ in range(250):
        n = rng.randint(2, 10)
        yield (n, random_tree(n, rng.randrange(10**9), rng.choice((0.0, 0.3, 0.5, 0.7, 1.0))))
