"""Tests for Asteroid Collision. Expected outputs come from solution.py, checked against brute(),
which resolves one collision at a time.

The time-limited tests defeat naive(), which simulates the asteroids round by round. In both
large inputs only one pair collides per round, so it needs about n rounds of O(n): O(n²)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 9, -4, 2],), "expect": [3, 9, 2]},
    {"name": "Example 2", "args": ([6, -6, -1],), "expect": [-1]},
    {"name": "Example 3", "args": ([-3, 2, 5, -8, 4],), "expect": [-3, -8, 4]},
]


def one_giant(right: int, left: int, seed: int) -> list[int]:
    """`right` small right-movers, then a giant moving left that destroys all of them, then
    `left` small left-movers that follow it and never meet anything."""
    rng = random.Random(seed)
    return (
        [rng.randint(1, 9) for _ in range(right)]
        + [-1000]
        + [-rng.randint(1, 9) for _ in range(left)]
    )


def random_row(rng: random.Random, n: int, top: int) -> list[int]:
    """n asteroids of sizes 1 to top, each moving either way."""
    return [rng.choice([-1, 1]) * rng.randint(1, top) for _ in range(n)]


def wall(n: int) -> list[int]:
    """n right-movers of size 5, then n left-movers of size 1: each small one explodes on the
    wall, one at a time."""
    return [5] * n + [-1] * n


HIDDEN = [
    {"name": "one asteroid moving right", "args": ([5],), "expect": [5]},
    {"name": "one asteroid moving left", "args": ([-5],), "expect": [-5]},
    {"name": "all moving right", "args": ([1, 2, 3],), "expect": [1, 2, 3]},
    {"name": "all moving left", "args": ([-1, -2, -3],), "expect": [-1, -2, -3]},
    {
        "name": "flying apart: left-movers first",
        "args": ([-2, -1, 1, 2],),
        "expect": [-2, -1, 1, 2],
    },
    {"name": "an equal pair", "args": ([5, -5],), "expect": []},
    {
        "name": "a left-mover destroys some, then explodes",
        "args": ([1, 2, 3, 10, -5],),
        "expect": [1, 2, 3, 10],
    },
    {"name": "a left-mover destroys everything", "args": ([1, 2, 3, -10],), "expect": [-10]},
    {"name": "equal sizes in a chain", "args": ([2, 2, -2],), "expect": [2]},
    {
        "name": "several left-movers wear one down",
        "args": ([10, -2, -3, -10, 7],),
        "expect": [7],
    },
    {"name": "the largest sizes", "args": ([1000, -1000, -1, 1],), "expect": [-1, 1]},
    {
        "name": "survivors on both sides",
        "args": ([-1000, 999, -998, 1000],),
        "expect": [-1000, 999, 1000],
    },
    {"name": "300 random asteroids", "args": (random_row(random.Random(132), 300, 50),)},
    {
        "name": "15,001 asteroids: one giant against 10,000",
        "args": (one_giant(10_000, 5_000, 1320),),
        "limit_ms": 500,
    },
    {
        "name": "20,000 asteroids: small ones against a wall",
        "args": (wall(10_000),),
        "limit_ms": 500,
    },
]


def collide(a: int, b: int) -> list[int]:
    """What is left of a right-mover a and a left-mover b after they meet."""
    if a > -b:
        return [a]
    if a < -b:
        return [b]
    return []


def brute(asteroids):
    """Find the first right-mover that has a left-mover just after it, resolve that one
    collision, and repeat until no such pair is left."""
    rocks = list(asteroids)
    while True:
        for i in range(len(rocks) - 1):
            if rocks[i] > 0 > rocks[i + 1]:
                rocks[i : i + 2] = collide(rocks[i], rocks[i + 1])
                break
        else:
            return rocks


def naive(asteroids):
    """Simulate in rounds: in each round, every right-mover with a left-mover just after it
    collides with it. Stop when a round changes nothing."""
    rocks = list(asteroids)
    while True:
        nxt, i, changed = [], 0, False
        while i < len(rocks):
            if i + 1 < len(rocks) and rocks[i] > 0 > rocks[i + 1]:
                nxt += collide(rocks[i], rocks[i + 1])
                i += 2
                changed = True
            else:
                nxt.append(rocks[i])
                i += 1
        if not changed:
            return nxt
        rocks = nxt


def random_cases(rng: random.Random):
    for _ in range(500):
        n = rng.randint(1, 10)
        top = rng.choice([2, 4, 10])  # small sizes make many equal pairs
        yield (random_row(rng, n, top),)
