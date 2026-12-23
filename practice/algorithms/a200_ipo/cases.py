"""Tests for IPO. Expected outputs come from solution.py, checked against brute() (a search over
every set of projects, so the hidden tests without a time limit stay small)."""

import random
from functools import cache

SHOWN = [
    {"name": "Example 1", "args": (2, 1, [2, 5, 3], [0, 4, 1]), "expect": 9},
    {"name": "Example 2", "args": (3, 0, [1, 2, 3], [1, 1, 2]), "expect": 0},
    {"name": "Example 3", "args": (5, 2, [4, 1], [2, 0]), "expect": 7},
]


def locked_jackpots(n: int, seed: int) -> tuple[int, int, list[int], list[int]]:
    """n/2 small projects whose requirements rise slowly, so each step unlocks a few more, and
    n/2 big-profit projects whose requirement is never reached. Scanning every project at every
    step (or scanning from the most profitable down) wades through the locked ones each time."""
    rng = random.Random(seed)
    half = n // 2
    profits = [rng.randint(1, 9) for _ in range(half)] + [10_000] * half
    capital = sorted(rng.randint(0, 5 * i) for i in range(half)) + [1_000_000] * half
    order = list(range(n))
    rng.shuffle(order)
    return half, 0, [profits[i] for i in order], [capital[i] for i in order]


def all_affordable(n: int, seed: int) -> tuple[int, int, list[int], list[int]]:
    """Every project is affordable from the start: take the best half of n profits."""
    rng = random.Random(seed)
    profits = [rng.randint(0, 10_000) for _ in range(n)]
    capital = [rng.randint(0, 999) for _ in range(n)]
    return n // 2, 1_000, profits, capital


def random_projects(n: int, k: int, seed: int) -> tuple[int, int, list[int], list[int]]:
    rng = random.Random(seed)
    profits = [rng.randint(0, 20) for _ in range(n)]
    capital = [rng.randint(0, 40) for _ in range(n)]
    return k, rng.randint(0, 5), profits, capital


HIDDEN = [
    {"name": "requirement equal to capital", "args": (1, 5, [1, 9], [0, 5]), "expect": 14},
    {"name": "everything affordable", "args": (2, 0, [1, 2, 3], [0, 0, 0]), "expect": 5},
    {"name": "a small profit unlocks a big one", "args": (2, 0, [5, 1], [1, 0]), "expect": 6},
    {"name": "one project, out of reach", "args": (1, 3, [10], [4]), "expect": 3},
    {"name": "zero profits", "args": (3, 2, [0, 0, 0], [0, 1, 2]), "expect": 2},
    {"name": "k = 1 takes the best", "args": (1, 10, [3, 8, 6], [0, 10, 11]), "expect": 18},
    {
        "name": "a chain of unlocks",
        "args": (4, 0, [1, 2, 4, 1, 9], [0, 0, 2, 3, 7]),
        "expect": 16,
    },
    {"name": "the jackpot just out of reach", "args": (3, 0, [1, 2, 4, 1, 9], [0, 0, 2, 3, 7])},
    {"name": "equal projects", "args": (2, 1, [4, 4, 4], [1, 1, 1]), "expect": 9},
    {
        "name": "large starting capital",
        "args": (2, 1_000_000_000, [10_000, 1, 9_999], [1_000_000_000, 0, 999_999_999]),
        "expect": 1_000_019_999,
    },
    {"name": "12 random projects", "args": random_projects(12, 5, 3)},
    {"name": "14 random projects, k = n", "args": random_projects(14, 14, 4)},
    {"name": "8,000 projects, half locked", "args": locked_jackpots(8_000, 5), "limit_ms": 500},
    {"name": "8,000 affordable projects", "args": all_affordable(8_000, 6), "limit_ms": 500},
]


def brute(k, w, profits, capital):
    """Try every order: the state is the set of projects done (as a bitmask), which also fixes
    the capital."""
    n = len(profits)

    @cache
    def best(mask: int, left: int) -> int:
        cap = w + sum(profits[i] for i in range(n) if mask >> i & 1)
        result = cap
        if left:
            for i in range(n):
                if not mask >> i & 1 and capital[i] <= cap:
                    result = max(result, best(mask | 1 << i, left - 1))
        return result

    return best(0, min(k, n))


def naive(k, w, profits, capital):
    """Scan every project at every step for the best affordable one: O(n·k). The large tests
    must reject it."""
    n = len(profits)
    done = [False] * n
    for _ in range(k):
        best = max(
            (i for i in range(n) if not done[i] and capital[i] <= w),
            key=profits.__getitem__,
            default=-1,
        )
        if best < 0:
            break
        done[best] = True
        w += profits[best]
    return w


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 7)
        profits = [rng.randint(0, 6) for _ in range(n)]
        capital = [rng.randint(0, 8) for _ in range(n)]
        yield (rng.randint(1, n + 1), rng.randint(0, 4), profits, capital)
