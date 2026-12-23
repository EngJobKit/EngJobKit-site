"""Tests for Best Time to Buy and Sell Stock with Transaction Fee. Expected outputs come from
solution.py, checked against brute(), which tries every set of trades, on every small case and on
random ones.

The time-limited tests defeat the O(n²) table that tries every buy day for each sell day (naive()
below, with the inner maximum taken by a built-in so it runs at C speed), and any exponential
search over buy, sell or wait."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([1, 6, 4, 9, 2, 8], 3), "expect": 8},
    {"name": "Example 2", "args": ([1, 6, 4, 9, 2, 8], 0), "expect": 16},
    {"name": "Example 3", "args": ([4, 6, 5, 7], 4), "expect": 0},
]


def random_walk(seed: int, n: int) -> list[int]:
    """Prices that drift up and down by small steps, between 1 and 999."""
    rng = random.Random(seed)
    price, out = 500, []
    for _ in range(n):
        price = min(999, max(1, price + rng.randint(-25, 25)))
        out.append(price)
    return out


def sawtooth(seed: int, n: int) -> list[int]:
    """Rises and falls of random sizes, some above the fee and some below."""
    rng = random.Random(seed)
    return [rng.randint(1, 499) if i % 2 else rng.randint(400, 999) for i in range(n)]


HIDDEN = [
    {"name": "one day", "args": ([5], 1), "expect": 0},
    {"name": "a rise bigger than the fee", "args": ([2, 9], 3), "expect": 4},
    {"name": "a rise equal to the fee", "args": ([2, 5], 3), "expect": 0},
    {"name": "falling prices", "args": ([9, 7, 4, 2], 0), "expect": 0},
    {"name": "flat prices, no fee", "args": ([3, 3, 3], 0), "expect": 0},
    {"name": "hold through a shallow dip", "args": ([1, 6, 4, 9], 3), "expect": 5},
    {"name": "sell before a deep dip", "args": ([1, 9, 2, 8], 3), "expect": 8},
    {"name": "small rises add up to one trade", "args": ([5, 7, 6, 8, 7, 9], 3), "expect": 1},
    {"name": "fee bigger than any gain", "args": ([1, 40, 2, 39], 49_999), "expect": 0},
    {"name": "largest prices, no fee", "args": ([1, 49_999, 1, 49_999], 0), "expect": 99_996},
    {"name": "twelve mixed days", "args": ([3, 8, 1, 9, 4, 4, 7, 2, 6, 10, 5, 1], 2)},
    # O(n²) never finishes 20,000 days; one pass takes a few ms.
    {"name": "20,000 days, a random walk", "args": (random_walk(5, 20_000), 10), "limit_ms": 500},
    {"name": "20,000 days, a sawtooth", "args": (sawtooth(6, 20_000), 250), "limit_ms": 500},
]


def brute(prices, fee):
    """Choose each next trade's buy and sell days, after the last sale (small inputs only)."""

    def best(start):
        most = 0
        for buy in range(start, len(prices)):
            for sell in range(buy + 1, len(prices)):
                most = max(most, prices[sell] - prices[buy] - fee + best(sell + 1))
        return most

    return best(0)


def naive(prices, fee):
    """best[i] = the most profit using the days before i, trying every buy day for each sell
    day: O(n²)."""
    best = [0] * (len(prices) + 1)
    base = []  # base[j] = best[j] - prices[j]: buy on day j after the trades before it
    for i, p in enumerate(prices):
        base.append(best[i] - p)
        best[i + 1] = max(best[i], p - fee + max(base))
    return best[-1]


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 9)
        prices = [rng.randint(1, rng.choice([6, 20, 100])) for _ in range(n)]
        yield prices, rng.choice([0, 1, 2, 3, 5, 10])
