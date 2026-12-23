"""Tests for Online Stock Span. Expected results come from solution.py, checked against Brute,
which scans back over every earlier price."""

import random


def days(prices: list[int]) -> list:
    return [["StockSpanner"]] + [["next", p] for p in prices]


SHOWN = [
    {
        "name": "Example 1",
        "ops": days([30, 25, 28, 28, 40, 21, 35]),
        "expect": [None, 1, 1, 2, 3, 5, 1, 2],
    },
    {"name": "Example 2", "ops": days([12, 12, 9, 12]), "expect": [None, 1, 2, 1, 4]},
]


def random_prices(n: int, top: int, seed: float) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(1, top) for _ in range(n)]


def rise_then_fall(up: int, down: int) -> list[int]:
    """Prices that creep up, three days at each price, then fall one a day. Scanning back on
    a rising day passes every earlier day."""
    rising = [1 + i // 3 for i in range(up)]
    return rising + [max(1, rising[-1] - 1 - i) for i in range(down)]


HIDDEN = [
    {"name": "one day", "ops": days([7])},
    {"name": "falling prices", "ops": days([50, 40, 30, 20, 10])},
    {"name": "rising prices", "ops": days([10, 20, 30, 40, 50])},
    {"name": "the same price every day", "ops": days([8, 8, 8, 8, 8])},
    {"name": "a new high covers everything", "ops": days([60, 70, 20, 50, 40, 90])},
    {"name": "a valley", "ops": days([10, 5, 1, 5, 10])},
    {"name": "zigzag", "ops": days([3, 9, 2, 8, 1, 7, 6, 10])},
    {"name": "equal to an earlier peak", "ops": days([5, 9, 4, 6, 9, 3, 9])},
    {"name": "the extremes", "ops": days([100000, 1, 1, 100000, 99999, 100000])},
    {
        "name": "300 random days",
        "ops": days(random_prices(300, 100, 298)),
    },
    {"name": "9,000 days at one price", "ops": days([7] * 9_000), "limit_ms": 100},
    {
        "name": "5,000 rising days, then 2,000 falling",
        "ops": days(rise_then_fall(5_000, 2_000)),
        "limit_ms": 100,
    },
]


class Brute:
    """Obviously correct: keep every price, and count back from today until a higher one."""

    def __init__(self):
        self.prices = []

    def next(self, price):
        self.prices.append(price)
        span = 0
        for p in reversed(self.prices):
            if p > price:
                break
            span += 1
        return span


def random_cases(rng: random.Random):
    for _ in range(200):
        yield days(random_prices(rng.randint(1, 30), rng.choice([3, 10, 100]), rng.random()))
