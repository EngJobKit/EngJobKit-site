"""Tests for Total Cost to Hire K Workers. Expected outputs come from solution.py, checked against
brute() (the rules played on a list).

Costs go up to 10^9 here (LeetCode stops at 10^5), so a small test can have a total over 2^31 and
the Java and C++ signatures return a 64-bit long."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([7, 3, 9, 8, 2, 6, 5], 3, 2), "expect": 10},
    {"name": "Example 2", "args": ([5, 2, 8, 2, 5], 3, 1), "expect": 12},
    {"name": "Example 3", "args": ([3, 1, 2], 2, 4), "expect": 3},
]


def random_costs(n: int, top: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(1, top) for _ in range(n)]


HIDDEN = [
    {"name": "one worker", "args": ([42], 1, 1), "expect": 42},
    {"name": "a tie goes to the front", "args": ([2, 9, 1, 2], 2, 1), "expect": 4},
    {"name": "hire everyone", "args": ([4, 4, 4], 3, 1), "expect": 12},
    {"name": "windows cover everyone", "args": ([6, 1, 5, 2, 4], 3, 3), "expect": 7},
    {"name": "windows meet after a few hires", "args": ([1, 9, 9, 3, 9, 9, 2], 4, 2)},
    {"name": "the cheapest stays in the middle", "args": ([5, 6, 1, 7, 4], 2, 1), "expect": 9},
    {"name": "all hires from the back", "args": ([9, 9, 9, 3, 2, 1], 3, 1), "expect": 6},
    {"name": "all equal costs", "args": ([5] * 8, 5, 2), "expect": 25},
    {
        "name": "total over 2^31",
        "args": ([10**9, 10**9, 10**9], 3, 1),
        "expect": 3 * 10**9,
    },
    {"name": "candidates = 1 on a longer line", "args": (random_costs(30, 20, 3), 10, 1)},
    {"name": "200 workers, big costs", "args": (random_costs(200, 10**9, 4), 80, 15)},
    {
        "name": "30,000 workers, k = 20,000",
        "args": (random_costs(30_000, 99, 5), 20_000, 10_000),
        "limit_ms": 500,
    },
    {
        "name": "30,000 workers, windows that soon overlap",
        "args": (random_costs(30_000, 99, 6), 15_000, 12_000),
        "limit_ms": 500,
    },
]


def brute(costs, k, candidates):
    """Play the rules on a list of (cost, index); min() over tuples breaks ties by index."""
    line = list(enumerate(costs))
    total = 0
    for _ in range(k):
        if len(line) <= 2 * candidates:
            visible = range(len(line))
        else:
            visible = list(range(candidates)) + list(range(len(line) - candidates, len(line)))
        pick = min(visible, key=lambda i: (line[i][1], line[i][0]))
        total += line.pop(pick)[1]
    return total


def naive(costs, k, candidates):
    """The list simulation a solver writes first: scan both windows and pop from the middle of
    a list, O(k·(c + n)). The large tests must reject it."""
    line = list(costs)
    total = 0
    for _ in range(k):
        if len(line) <= 2 * candidates:
            i = line.index(min(line))
        else:
            window = line[:candidates] + line[-candidates:]
            j = window.index(min(window))
            i = j if j < candidates else len(line) - 2 * candidates + j
        total += line.pop(i)
    return total


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 10)
        costs = [rng.randint(1, rng.choice([3, 10])) for _ in range(n)]
        yield (costs, rng.randint(1, n), rng.randint(1, n))
