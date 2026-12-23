"""Tests for Best Time to Buy and Sell Stock IV. Expected outputs come from solution.py, checked
against brute(), which tries every set of trades, on every small case and on random ones.

The time-limited tests defeat the table that tries every buy day for every sell day, O(k × n²)
(naive() below, with the inner maximum taken by a built-in so it runs at C speed), and any
solution that loops or allocates up to k = 10^9 without noticing that n days allow at most n // 2
trades. A memoized top-down O(n × k) solution fits in the limit, though in Java and C++ its
3,000-deep recursion is too much for the browser's stack."""

import random

SHOWN = [
    {"name": "Example 1", "args": (2, [4, 1, 5, 2, 9, 6, 7]), "expect": 11},
    {"name": "Example 2", "args": (3, [4, 1, 5, 2, 9, 6, 7]), "expect": 12},
    {"name": "Example 3", "args": (10**9, [3, 1, 4, 1, 5]), "expect": 7},
]


def random_walk(seed: int, n: int) -> list[int]:
    """Prices that drift up and down by small steps, between 0 and 1000."""
    rng = random.Random(seed)
    price, out = 500, []
    for _ in range(n):
        price = min(1000, max(0, price + rng.randint(-30, 30)))
        out.append(price)
    return out


HIDDEN = [
    {"name": "one day", "args": (1, [5]), "expect": 0},
    {"name": "one trade", "args": (1, [6, 2, 7, 3, 9]), "expect": 7},
    {"name": "one trade spans two rises", "args": (1, [1, 4, 2, 9]), "expect": 8},
    {"name": "falling prices", "args": (3, [9, 8, 6, 3, 1]), "expect": 0},
    {"name": "flat prices", "args": (2, [4, 4, 4, 4]), "expect": 0},
    {"name": "the best single trade splits in two", "args": (2, [1, 7, 2, 8]), "expect": 12},
    {"name": "more trades allowed than rises", "args": (5, [1, 3, 2, 6]), "expect": 6},
    {"name": "k is exactly half the days", "args": (3, [1, 5, 2, 6, 3, 7]), "expect": 12},
    {"name": "k is one short of half the days", "args": (2, [1, 5, 2, 6, 3, 7])},
    {"name": "zeros and the largest prices", "args": (2, [0, 1000, 0, 1000, 0, 1000])},
    {"name": "ten mixed days, three trades", "args": (3, [3, 8, 1, 9, 4, 4, 7, 2, 6, 10])},
    # O(k × n²) never finishes 3,000 days with k = 100; O(n × k) takes a few ms.
    {"name": "3,000 days, k = 100", "args": (100, random_walk(7, 3000)), "limit_ms": 1500},
    # A billion trades allowed: nothing may loop or allocate up to k.
    {"name": "3,000 days, k = 10^9", "args": (10**9, random_walk(8, 3000)), "limit_ms": 500},
]


def brute(k, prices):
    """Choose each next trade's buy and sell days, after the last sale (small inputs only)."""

    def best(start, left):
        if left == 0:
            return 0
        most = 0
        for buy in range(start, len(prices)):
            for sell in range(buy + 1, len(prices)):
                gain = prices[sell] - prices[buy] + best(sell + 1, left - 1)
                most = max(most, gain)
        return most

    return best(0, min(k, len(prices)))


def naive(k, prices):
    """best[t][i] = the most profit with at most t trades within days 0..i, trying every buy day
    for each sell day: O(k × n²), and no cap on k."""
    n = len(prices)
    prev = [0] * n
    for _ in range(k):
        # Buying on day j after at most t - 1 trades (a sale that same day is fine).
        base = [prev[j] - prices[j] for j in range(n)]
        cur = [0] * n
        for i in range(1, n):
            cur[i] = max(cur[i - 1], prices[i] + max(base[:i]))
        prev = cur
    return prev[-1]


def random_cases(rng: random.Random):
    for _ in range(250):
        n = rng.randint(1, 9)
        top = rng.choice([5, 20, 1000])
        k = rng.choice([1, 2, 3, 4, 10**9])
        yield k, [rng.randint(0, top) for _ in range(n)]
