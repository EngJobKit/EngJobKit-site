"""Tests for Best Time to Buy and Sell Stock with Cooldown. Expected outputs come from
solution.py, checked against brute().

The large tests have 1,000 days, so a memoized top-down solution recurses at most about 1,000
calls deep, which the browser's Java and C++ handle. The plain recursion without a memo is
exponential and never finishes on them."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 5, 1, 1, 4],), "expect": 6},
    {"name": "Example 2", "args": ([3, 1, 4, 2, 6],), "expect": 5},
    {"name": "Example 3", "args": ([9, 7, 4],), "expect": 0},
]


def random_prices(seed: int, n: int) -> list[int]:
    rng = random.Random(seed)  # one generator for the whole list
    return [rng.randint(0, 1000) for _ in range(n)]


HIDDEN = [
    {"name": "one day", "args": ([5],), "expect": 0},
    {"name": "two days, rising", "args": ([1, 1000],), "expect": 999},
    {"name": "two days, falling", "args": ([4, 2],), "expect": 0},
    {"name": "all equal", "args": ([3, 3, 3, 3],), "expect": 0},
    {"name": "only rising: one long trade", "args": ([1, 2, 3, 4, 5, 6],), "expect": 5},
    {"name": "zero prices", "args": ([0, 0, 1000, 0, 1000],), "expect": 1000},
    {"name": "zigzag", "args": ([1, 3, 1, 3, 1, 3, 1, 3],), "expect": 4},
    {"name": "sell a day later instead", "args": ([1, 4, 2, 7],), "expect": 6},
    {"name": "the cooldown day is the cheapest", "args": ([1, 5, 0, 3, 8],), "expect": 9},
    {"name": "rise at the very end", "args": ([8, 6, 4, 2, 1, 9],), "expect": 8},
    {"name": "twelve days", "args": ([6, 1, 3, 2, 4, 7, 3, 5, 9, 2, 8, 4],)},
    # The plain buy-or-wait, sell-or-wait recursion never finishes on these without a memo.
    {"name": "1,000 random prices", "args": (random_prices(259, 1000),), "limit_ms": 500},
    {"name": "1,000 days of zigzag", "args": ([1, 1000] * 500,), "limit_ms": 500},
]


def brute(prices):
    """Try every list of trades (buy day, later sell day), each next buy at least two days after
    the previous sale (small inputs only)."""
    n = len(prices)

    def best_from(day):  # the most profit from trades that all start on or after `day`
        result = 0  # no more trades
        for buy in range(day, n):
            for sell in range(buy + 1, n):
                result = max(result, prices[sell] - prices[buy] + best_from(sell + 2))
        return result

    return best_from(0)


def naive(prices):
    """The plain recursion on (day, holding) without a memo: exponential."""

    def best(i, holding):
        if i >= len(prices):
            return 0
        if holding:
            return max(best(i + 1, True), prices[i] + best(i + 2, False))  # wait, or sell
        return max(best(i + 1, False), best(i + 1, True) - prices[i])  # wait, or buy

    return best(0, False)


def random_cases(rng: random.Random):
    for _ in range(200):
        yield ([rng.randint(0, 9) for _ in range(rng.randint(1, 9))],)
