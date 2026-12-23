"""Tests for Cheapest Flights Within K Stops. Expected outputs come from solution.py, checked
against brute(), a table of the cheapest price to reach each city with exactly t flights.

The time-limited tests are layered: src, then layers of cities where every city flies to every
city of the next layer, then dst. A search over routes (naive() below, a depth-first search that
also gives up on a route once it costs as much as the best found) has millions of routes to try.
Every price is 1,000 plus a little noise, so a part-built route stays cheaper than the best full
one until its last flights and pruning barely helps; and when dst needs one stop more than k
allows, there is no best price to prune with at all. Bellman-Ford does k + 1 rounds over a few
hundred flights."""

import math
import random

EXAMPLE = [[0, 1, 50], [1, 3, 50], [0, 2, 20], [2, 1, 10], [0, 3, 200]]


def layered(width, layers, seed):
    """(n, flights, src, dst): src 0, then `layers` layers of `width` cities, then dst. Every
    city flies to every city of the next layer, so each trip makes exactly `layers` stops."""
    rng = random.Random(seed)
    n = 2 + width * layers
    dst = n - 1

    def layer(i):
        return range(1 + i * width, 1 + (i + 1) * width)

    def price():
        return 1000 + rng.randint(0, 9)

    flights = [[0, c, price()] for c in layer(0)]
    for i in range(layers - 1):
        flights += [[a, b, price()] for a in layer(i) for b in layer(i + 1)]
    flights += [[c, dst, price()] for c in layer(layers - 1)]
    rng.shuffle(flights)
    return n, flights, 0, dst


def dense(n, share, seed):
    """About share * n * (n - 1) / 2 flights: each pair of cities gets a flight in one random
    direction, with a random price."""
    rng = random.Random(seed)
    flights = []
    for a in range(n):
        for b in range(a + 1, n):
            if rng.random() < share:
                frm, to = (a, b) if rng.random() < 0.5 else (b, a)
                flights.append([frm, to, rng.randint(1, 10_000)])
    rng.shuffle(flights)
    return flights


def chain(n, price):
    """Flights 0 -> 1 -> ... -> n - 1, each costing price."""
    return [[c, c + 1, price] for c in range(n - 1)]


SHOWN = [
    {"name": "Example 1", "args": (4, EXAMPLE, 0, 3, 1), "expect": 100},
    {"name": "Example 2", "args": (4, EXAMPLE, 0, 3, 2), "expect": 80},
    {"name": "Example 3", "args": (4, EXAMPLE, 0, 3, 0), "expect": 200},
    {"name": "Example 4", "args": (3, [[0, 1, 5], [1, 0, 5]], 0, 2, 2), "expect": -1},
]

HIDDEN = [
    {"name": "no flights at all", "args": (2, [], 0, 1, 1), "expect": -1},
    {"name": "one direct flight, no stops", "args": (2, [[0, 1, 7]], 0, 1, 0), "expect": 7},
    {"name": "the only flight goes the wrong way", "args": (2, [[1, 0, 7]], 0, 1, 1), "expect": -1},
    {
        "name": "the only route needs more stops than allowed",
        "args": (4, chain(4, 3), 0, 3, 1),
        "expect": -1,
    },
    {
        "name": "updating in place would chain flights",
        "args": (4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 100]], 0, 3, 1),
        "expect": 100,
    },
    {
        "name": "a cheap way into a city uses up the stops",
        "args": (4, [[0, 1, 1], [1, 2, 1], [0, 2, 5], [2, 3, 1]], 0, 3, 1),
        "expect": 6,
    },
    {
        "name": "flights in a loop don't help",
        "args": (3, [[0, 1, 10], [1, 0, 1], [1, 2, 10]], 0, 2, 2),
        "expect": 20,
    },
    {
        "name": "the cheapest trip uses every stop allowed",
        "args": (10, [*chain(10, 1), [0, 9, 100]], 0, 9, 8),
        "expect": 9,
    },
    {
        "name": "one stop short of the cheap trip",
        "args": (10, [*chain(10, 1), [0, 9, 100]], 0, 9, 7),
        "expect": 100,
    },
    {
        "name": "src has a higher number than dst",
        "args": (5, [[4, 2, 3], [2, 0, 3], [4, 1, 2], [1, 0, 5], [3, 4, 1]], 4, 0, 1),
        "expect": 6,
    },
    {
        "name": "100 cities, 3,013 random flights, 3 stops",
        "args": (100, dense(100, 0.6, 1), 7, 93, 3),
    },
    {
        "name": "100 cities, 1,492 flights, any number of stops",
        "args": (100, dense(100, 0.3, 2), 50, 3, 99),
    },
    {
        "name": "9 layers of 6 cities, exactly enough stops",
        "args": (*layered(6, 9, 243), 9),
        "limit_ms": 500,
    },
    {
        "name": "10 layers of 6 cities, one stop too few",
        "args": (*layered(6, 10, 244), 9),
        "expect": -1,
        "limit_ms": 500,
    },
]


def brute(n, flights, src, dst, k):
    """Row t holds the cheapest price to reach each city with exactly t flights, built from row
    t - 1. The answer is the best price for dst over rows 1 to k + 1."""
    row = [math.inf] * n
    row[src] = 0
    best = math.inf
    for _ in range(k + 1):
        nxt = [math.inf] * n
        for frm, to, price in flights:
            nxt[to] = min(nxt[to], row[frm] + price)
        row = nxt
        best = min(best, row[dst])
    return best if best != math.inf else -1


def naive(n, flights, src, dst, k):
    """The plausible slow version: depth-first search over every route with at most k + 1
    flights, never revisiting a city on the route and dropping a route once it costs as much as
    the best trip found. Correct, but the routes multiply with every stop."""
    out = [[] for _ in range(n)]
    for frm, to, price in flights:
        out[frm].append((to, price))
    best = math.inf
    on_route = [False] * n

    def search(city, cost, flights_left):
        nonlocal best
        if cost >= best:
            return
        if city == dst:
            best = cost
            return
        if flights_left == 0:
            return
        on_route[city] = True
        for nxt, price in out[city]:
            if not on_route[nxt]:
                search(nxt, cost + price, flights_left - 1)
        on_route[city] = False

    search(src, 0, k + 1)
    return best if best != math.inf else -1


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(2, 7)
        pairs = [(a, b) for a in range(n) for b in range(n) if a != b]
        chosen = rng.sample(pairs, rng.randint(0, min(len(pairs), 14)))
        flights = [[a, b, rng.randint(1, 20)] for a, b in chosen]
        src, dst = rng.sample(range(n), 2)
        yield (n, flights, src, dst, rng.randint(0, n - 1))
