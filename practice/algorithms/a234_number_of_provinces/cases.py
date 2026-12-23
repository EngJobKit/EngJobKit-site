"""Tests for Number of Provinces. Expected outputs come from solution.py, checked against brute()
(one full search per city, comparing the sets they reach) on every case and on random ones.

There is no time limit: the matrix has at most 200 x 200 entries, so even the O(n^3) brute force
finishes in a fraction of a second, and no limit could separate it from the O(n^2) search. The
200-city tests check correctness at full size: a long chain in scrambled order (a deep search),
no roads at all, and many provinces of mixed sizes."""

import random


def matrix(n, roads):
    """The n x n matrix for a list of roads (pairs of cities), with 1s on the diagonal."""
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        m[i][i] = 1
    for a, b in roads:
        m[a][b] = m[b][a] = 1
    return m


def chain(cities):
    """Roads joining each city of the list to the next one."""
    return list(zip(cities, cities[1:], strict=False))


def scrambled_chain(n, seed):
    """One province: a chain through all n cities, visited in a random order."""
    order = list(range(n))
    random.Random(seed).shuffle(order)
    return matrix(n, chain(order))


def random_provinces(n, groups, extra, seed):
    """Cities dealt at random into `groups` provinces. Each province is a random tree (so it is
    connected) plus `extra` random roads inside provinces."""
    rng = random.Random(seed)
    cities = list(range(n))
    rng.shuffle(cities)
    members = [cities[g::groups] for g in range(groups)]
    roads = []
    for group in members:
        for i in range(1, len(group)):
            roads.append((group[i], group[rng.randrange(i)]))
    for _ in range(extra):
        group = rng.choice([g for g in members if len(g) > 1])
        roads.append(tuple(rng.sample(group, 2)))
    return matrix(n, roads)


SHOWN = [
    {
        "name": "Example 1",
        "args": (
            [
                [1, 0, 0, 1, 0],
                [0, 1, 0, 1, 0],
                [0, 0, 1, 0, 1],
                [1, 1, 0, 1, 0],
                [0, 0, 1, 0, 1],
            ],
        ),
        "expect": 2,
    },
    {"name": "Example 2", "args": ([[1, 0, 0], [0, 1, 0], [0, 0, 1]],), "expect": 3},
    {
        "name": "Example 3",
        "args": ([[1, 1, 0, 0], [1, 1, 1, 0], [0, 1, 1, 1], [0, 0, 1, 1]],),
        "expect": 1,
    },
]

HIDDEN = [
    {"name": "one city", "args": ([[1]],), "expect": 1},
    {"name": "two cities with a road", "args": ([[1, 1], [1, 1]],), "expect": 1},
    {"name": "two cities without a road", "args": ([[1, 0], [0, 1]],), "expect": 2},
    {"name": "8 cities, no roads", "args": (matrix(8, []),), "expect": 8},
    {"name": "8 cities, every pair joined", "args": ([[1] * 8 for _ in range(8)],), "expect": 1},
    {
        "name": "a chain in scrambled order",
        "args": (scrambled_chain(10, 1),),
        "expect": 1,
    },
    {
        "name": "even and odd cities",
        "args": (matrix(8, chain([0, 2, 4, 6]) + chain([7, 5, 3, 1])),),
        "expect": 2,
    },
    {
        "name": "the last city is alone",
        "args": (matrix(6, chain([0, 1, 2, 3, 4])),),
        "expect": 2,
    },
    {
        "name": "the first city is alone",
        "args": (matrix(6, chain([5, 4, 3, 2, 1])),),
        "expect": 2,
    },
    {
        "name": "joined only through the last city",
        "args": (matrix(7, [(0, 6), (6, 1), (2, 3)]),),
        "expect": 4,
    },
    {"name": "40 cities, random provinces", "args": (random_provinces(40, 9, 15, 2),)},
    {"name": "200 cities in one scrambled chain", "args": (scrambled_chain(200, 3),), "expect": 1},
    {"name": "200 cities, no roads", "args": (matrix(200, []),), "expect": 200},
    {"name": "200 cities, 25 provinces", "args": (random_provinces(200, 25, 300, 4),)},
    {"name": "200 cities, 3 dense provinces", "args": (random_provinces(200, 3, 4000, 5),)},
]


def brute(isConnected):
    """Search from every city separately and collect the set of cities it reaches. Cities in the
    same province reach the same set, so the number of different sets is the answer."""
    n = len(isConnected)
    reached = set()
    for start in range(n):
        seen, stack = {start}, [start]
        while stack:
            city = stack.pop()
            for other in range(n):
                if isConnected[city][other] and other not in seen:
                    seen.add(other)
                    stack.append(other)
        reached.add(frozenset(seen))
    return len(reached)


def random_cases(rng: random.Random):
    for _ in range(250):
        n = rng.randint(1, 9)
        p = rng.choice((0.0, 0.1, 0.2, 0.35, 0.6))
        roads = [(a, b) for a in range(n) for b in range(a + 1, n) if rng.random() < p]
        yield (matrix(n, roads),)
