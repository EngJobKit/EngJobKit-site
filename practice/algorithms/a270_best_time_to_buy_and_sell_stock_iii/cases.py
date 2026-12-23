"""Tests for Best Time to Buy and Sell Stock III. Expected outputs come from solution.py, checked
against brute(), which tries every pair of trades, on every small case and on random ones.

The time-limited tests defeat the O(n²) approaches: trying every split day with a one-trade pass
on each side (naive() below, with the passes done by built-ins so they run at C speed), or a
table that tries every buy day for every sell day."""

import random
from itertools import accumulate
from operator import sub

SHOWN = [
    {"name": "Example 1", "args": ([2, 6, 1, 3, 2, 8],), "expect": 11},
    {"name": "Example 2", "args": ([3, 5, 9, 12],), "expect": 9},
    {"name": "Example 3", "args": ([9, 7, 7, 4, 1],), "expect": 0},
]


def random_walk(seed: int, n: int) -> list[int]:
    """Prices that drift up and down by small steps, between 0 and 999."""
    rng = random.Random(seed)
    price, out = 500, []
    for _ in range(n):
        price = min(999, max(0, price + rng.randint(-20, 20)))
        out.append(price)
    return out


def sawtooth(seed: int, n: int) -> list[int]:
    """Many rises of random sizes: lots of tempting trades, and only two allowed."""
    rng = random.Random(seed)
    return [rng.randint(0, 99) if i % 2 else rng.randint(0, 999) for i in range(n)]


HIDDEN = [
    {"name": "one day", "args": ([5],), "expect": 0},
    {"name": "two days, rising", "args": ([1, 4],), "expect": 3},
    {"name": "flat prices", "args": ([6, 6, 6, 6],), "expect": 0},
    {"name": "the best single trade splits in two", "args": ([1, 7, 2, 8],), "expect": 12},
    {"name": "three rises: merge two of them", "args": ([1, 4, 2, 9, 3, 6],), "expect": 11},
    {"name": "three equal rises", "args": ([1, 5, 1, 5, 1, 5],), "expect": 8},
    {"name": "a fall, then a rise", "args": ([8, 5, 2, 4, 9],), "expect": 7},
    {"name": "the best trades are at both ends", "args": ([0, 9, 5, 4, 6, 3, 2, 8],)},
    {"name": "zeros and the largest prices", "args": ([0, 100_000, 0, 100_000],)},
    {"name": "twelve mixed days", "args": ([3, 8, 1, 9, 4, 4, 7, 2, 6, 10, 5, 1],)},
    # O(n²) in either form never finishes 20,000 days; one pass takes a few ms.
    {"name": "20,000 days, a random walk", "args": (random_walk(3, 20_000),), "limit_ms": 500},
    {"name": "20,000 days, a sawtooth", "args": (sawtooth(4, 20_000),), "limit_ms": 500},
]


def brute(prices):
    """Every single trade and every pair of trades that don't overlap (small inputs only)."""
    n = len(prices)
    trades = [(i, j, prices[j] - prices[i]) for i in range(n) for j in range(i + 1, n)]
    best = max([0] + [gain for _, _, gain in trades])
    for _, sell, first in trades:
        for buy, _, second in trades:
            if buy > sell:
                best = max(best, first + second)
    return best


def best_one_trade(prices):
    """The best single trade, at C speed: each price minus the lowest price up to it."""
    return max(map(sub, prices, accumulate(prices, min)), default=0)


def naive(prices):
    """Try every split day: the best trade before it plus the best trade from it on. O(n²)."""
    return max(
        best_one_trade(prices[:k]) + best_one_trade(prices[k:]) for k in range(len(prices) + 1)
    )


def random_cases(rng: random.Random):
    for _ in range(300):
        top = rng.choice([5, 20, 100_000])
        yield ([rng.randint(0, top) for _ in range(rng.randint(1, 10))],)
