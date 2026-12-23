"""Tests for Best Time to Buy and Sell Stock II. The time limits reject the O(n²) dynamic program
over "the day of the last trade". The greedy sum of rises and the O(n) hold/cash dynamic program
both pass."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 8, 2, 6, 7],), "expect": 10},
    {"name": "Example 2", "args": ([2, 4, 6, 9],), "expect": 7},
    {"name": "Example 3", "args": ([9, 7, 7, 2],), "expect": 0},
]

HIDDEN = [
    {"name": "one day", "args": ([5],), "expect": 0},
    {"name": "two days, rising", "args": ([1, 2],), "expect": 1},
    {"name": "two days, falling", "args": ([2, 1],), "expect": 0},
    {"name": "flat prices", "args": ([4, 4, 4],), "expect": 0},
    {"name": "always rising", "args": ([1, 2, 3, 4, 5],), "expect": 4},
    {"name": "always falling", "args": ([5, 4, 3, 2, 1],), "expect": 0},
    {"name": "zigzag", "args": ([1, 9, 1, 9, 1, 9],), "expect": 24},
    {"name": "valley in the middle", "args": ([5, 1, 5],), "expect": 4},
    {"name": "peak in the middle", "args": ([1, 5, 1],), "expect": 4},
    {"name": "plateaus", "args": ([1, 1, 3, 3, 2, 2, 5],), "expect": 5},
    {"name": "small rises inside a big one", "args": ([1, 3, 2, 4, 3, 5],)},
    {"name": "zeros and the top price", "args": ([0, 0, 10**4, 0, 10**4],), "expect": 2 * 10**4},
    {
        "name": "25,000 random days",
        "args": ([rng.randint(0, 9) for rng in [random.Random(63)] for _ in range(25_000)],),
        "limit_ms": 500,
    },
    {
        "name": "30,000 days, up and down every day",
        "args": ([1 if i % 2 == 0 else 9 for i in range(30_000)],),
        "limit_ms": 500,
    },
]


def brute(prices):
    """best[j] = the most profit by the end of day j, holding nothing. Either nothing is sold on
    day j, or the last trade buys on some day i < j and sells on day j."""
    best = [0] * len(prices)
    for j in range(1, len(prices)):
        best[j] = best[j - 1]
        for i in range(j):
            best[j] = max(best[j], best[i] + prices[j] - prices[i])
    return best[-1]


def naive(prices):
    """The same O(n²) dynamic program, with the inner loop done by max() on a slice (it runs in
    C, so it's much faster than brute()): the slow approach the time limits reject."""
    best = [0] * len(prices)
    gain = [0] * len(prices)  # gain[i] = best[i] - prices[i]: the value of buying on day i
    gain[0] = -prices[0]
    for j in range(1, len(prices)):
        best[j] = max(best[j - 1], max(gain[:j]) + prices[j])
        gain[j] = best[j] - prices[j]
    return best[-1]


def random_cases(rng: random.Random):
    for _ in range(200):
        yield ([rng.randint(0, 12) for _ in range(rng.randint(1, 10))],)
