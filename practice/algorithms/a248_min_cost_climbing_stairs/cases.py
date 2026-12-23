"""Tests for Min Cost Climbing Stairs. Expected outputs come from solution.py, checked against
brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([5, 12, 4],), "expect": 9},
    {"name": "Example 2", "args": ([7, 3],), "expect": 3},
    {"name": "Example 3", "args": ([2, 50, 3, 3, 40, 1, 1, 60, 2],), "expect": 12},
]


def randoms(n: int, low: int, high: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(n)]


HIDDEN = [
    {"name": "two equal stairs", "args": ([4, 4],), "expect": 4},
    {"name": "two stairs, the first is cheaper", "args": ([1, 6],), "expect": 1},
    {"name": "begin on stair 1", "args": ([9, 1, 9],), "expect": 1},
    {"name": "every stair is free", "args": ([0, 0, 0, 0, 0],), "expect": 0},
    {"name": "all equal", "args": ([5, 5, 5, 5, 5, 5],), "expect": 15},
    {"name": "cheapest next stair is wrong", "args": ([1, 2, 100, 1, 100],), "expect": 3},
    {"name": "increasing fees", "args": ([1, 2, 3, 4, 5, 6, 7, 8],), "expect": 16},
    {"name": "decreasing fees", "args": ([8, 7, 6, 5, 4, 3, 2, 1],), "expect": 16},
    {"name": "expensive last stair is skipped", "args": ([3, 1, 1, 9, 1, 4, 1, 999],)},
    {"name": "take two cheap stairs in a row", "args": ([0, 999, 0, 0, 999, 0, 999],)},
    # Plain recursion makes about 1.6^n calls: 1,000 stairs never finish without a memo.
    {
        "name": "1,000 random stairs",
        "args": (randoms(1000, 0, 999, seed=248),),
        "limit_ms": 500,
    },
    {
        "name": "1,000 stairs at the maximum fee",
        "args": ([999] * 1000,),
        "expect": 499_500,
        "limit_ms": 500,
    },
]


def brute(cost):
    """Try every set of stairs to stand on (small inputs only). A route goes from the ground
    (index -1) to the top (index n) in moves of one or two stairs, paying for each stair on it."""
    n = len(cost)
    best = None
    for mask in range(1 << n):
        route = [-1] + [i for i in range(n) if mask >> i & 1] + [n]
        if all(route[k + 1] - route[k] <= 2 for k in range(len(route) - 1)):
            total = sum(cost[i] for i in route[1:-1])
            best = total if best is None else min(best, total)
    return best


def naive(cost):
    """The plain recursion without a memo: exponential, so the large tests must reject it."""

    def reach(i):
        if i <= 1:
            return 0
        return min(reach(i - 1) + cost[i - 1], reach(i - 2) + cost[i - 2])

    return reach(len(cost))


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(2, 12)
        high = rng.choice([3, 20, 999])
        yield ([rng.randint(0, high) for _ in range(n)],)
