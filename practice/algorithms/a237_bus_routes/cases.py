"""Tests for Bus Routes. Expected outputs come from solution.py, checked against brute() (a graph
of buses built by intersecting every pair of routes, then a BFS over it) on every case and on
random ones.

The time-limited tests defeat a search over stops (naive() below), where one ride joins every two
stops of a route. Built as a graph or generated on the fly, it reads a route once per stop on it:
O(sum of L^2) for routes of L stops. Both tests have about 15,000 stops in total. In the first, one
route has 14,000 of them. In the second, two long routes share 7,500 stops, and many short routes
also pass through those shared stops. The search over buses reads each stop a constant number of
times and takes a few milliseconds."""

import random
from collections import defaultdict


def long_route(length, seed):
    """One very long route from the source, a short route that branches off it, and a third short
    route with the target. The answer is 3."""
    rng = random.Random(seed)
    ids = rng.sample(range(100_000), length + 4)
    main = ids[:length]
    source = main[0]
    hop = [main[length // 2], ids[length], ids[length + 1]]
    last = [ids[length + 1], ids[length + 2], ids[length + 3]]
    target = ids[length + 3]
    rng.shuffle(main)
    return [hop, main, last], source, target


def shared_stops(length, shared, shorts, seed):
    """Two long routes of `length` stops with `shared` stops in common, `shorts` short routes
    through two of the shared stops each, and a final route with the target that touches only
    the second long route. The source is on the first long route only. The answer is 3."""
    rng = random.Random(seed)
    own = length - shared
    ids = rng.sample(range(100_000), shared + 2 * own + 3 * shorts + 2)
    common, ids = ids[:shared], ids[shared:]
    first, ids = common + ids[:own], ids[own:]
    second, ids = common + ids[:own], ids[own:]
    routes = []
    for _ in range(shorts):
        routes.append(rng.sample(common, 2) + ids[:3])
        ids = ids[3:]
    source = first[-1]
    last = [second[-1], ids[0], ids[1]]
    target = ids[1]
    rng.shuffle(first)
    rng.shuffle(second)
    routes += [first, second, last]
    rng.shuffle(routes)
    return routes, source, target


def random_network(rng, buses, stops, max_len):
    routes = []
    for _ in range(buses):
        routes.append(rng.sample(range(stops), rng.randint(1, min(max_len, stops))))
    return routes


SHOWN = [
    {
        "name": "Example 1",
        "args": ([[1, 4, 6], [6, 8, 10], [10, 3]], 1, 3),
        "expect": 3,
    },
    {
        "name": "Example 2",
        "args": ([[1, 2, 3, 4, 5], [3, 30], [30, 40], [5, 40]], 1, 40),
        "expect": 2,
    },
    {"name": "Example 3", "args": ([[1, 2], [3, 4]], 1, 4), "expect": -1},
]

HIDDEN = [
    {"name": "source and target are the same stop", "args": ([[1, 2]], 5, 5), "expect": 0},
    {"name": "one bus serves both", "args": ([[7, 3, 9]], 9, 7), "expect": 1},
    {"name": "no bus stops at the source", "args": ([[1, 2], [2, 3]], 0, 3), "expect": -1},
    {"name": "no bus stops at the target", "args": ([[1, 2], [2, 3]], 1, 4), "expect": -1},
    {"name": "a route with a single stop", "args": ([[5], [5, 6], [6, 7]], 5, 7), "expect": 2},
    {
        "name": "the same pair of stops on two buses",
        "args": ([[1, 2], [2, 1], [2, 3]], 1, 3),
        "expect": 2,
    },
    {
        "name": "the long way round has fewer stops per bus",
        "args": ([[0, 1], [1, 2], [2, 3], [3, 4], [0, 9, 8, 7, 6, 5, 4]], 0, 4),
        "expect": 1,
    },
    {
        "name": "a hub stop on every bus",
        "args": ([[50, k, 100 + k] for k in range(1, 9)], 101, 108),
        "expect": 2,
    },
    {
        "name": "a chain of 12 buses",
        "args": ([[k, k + 1] for k in range(12)], 0, 12),
        "expect": 12,
    },
    {
        "name": "big stop numbers",
        "args": ([[999_999, 500_000], [500_000, 0], [0, 123_456]], 999_999, 123_456),
        "expect": 3,
    },
    {
        "name": "40 random buses",
        "args": (random_network(random.Random(1), 40, 120, 8), 3, 77),
    },
    {
        "name": "one route of 14,000 stops, then two short hops",
        "args": long_route(14_000, 2),
        "expect": 3,
        "limit_ms": 500,
    },
    {
        "name": "two long routes sharing 7,500 stops, with short routes through them",
        "args": shared_stops(7_800, 7_500, 50, 3),
        "expect": 3,
        "limit_ms": 300,
    },
]


def brute(routes, source, target):
    """Join two buses when their routes share a stop (by intersecting every pair of route sets),
    then BFS over buses from every bus through the source."""
    if source == target:
        return 0
    sets = [set(r) for r in routes]
    n = len(routes)
    dist = {b: 1 for b in range(n) if source in sets[b]}
    queue = list(dist)
    for bus in queue:
        if target in sets[bus]:
            return dist[bus]
        for other in range(n):
            if other not in dist and sets[bus] & sets[other]:
                dist[other] = dist[bus] + 1
                queue.append(other)
    return -1


def naive(routes, source, target):
    """BFS over stops, where one ride joins every two stops of a route, with each level built by
    set updates (C speed). Correct, but it reads a route once per stop on it: O(sum of L^2)."""
    if source == target:
        return 0
    buses_at = defaultdict(list)
    for bus, route in enumerate(routes):
        for stop in route:
            buses_at[stop].append(bus)
    seen, level, rides = {source}, [source], 0
    while level:
        rides += 1
        reached = set()
        for stop in level:
            for bus in buses_at[stop]:
                reached.update(routes[bus])
        reached -= seen
        if target in reached:
            return rides
        seen |= reached
        level = list(reached)
    return -1


def random_cases(rng: random.Random):
    for _ in range(300):
        stops = rng.randint(2, 12)
        routes = random_network(rng, rng.randint(1, 6), stops, rng.choice((2, 3, 5)))
        source = rng.randrange(stops + 1)  # stop `stops` is on no route
        target = rng.randrange(stops + 1) if rng.random() < 0.9 else source
        yield (routes, source, target)
