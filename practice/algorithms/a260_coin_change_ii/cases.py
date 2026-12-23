"""Tests for Coin Change II. Expected outputs come from solution.py, checked against brute().

Every answer fits in 32 bits, as the statement promises, but in "even coins, odd amount" the
counts for the even amounts pass 2^63: Java and C++ solutions must let them wrap. A memoized
top-down solution recurses about amount / smallest coin + len(coins) calls deep, which stays
near 1,000 in every test, so the browser's Java and C++ can run one."""

import random

SHOWN = [
    {"name": "Example 1", "args": (6, [1, 2, 3]), "expect": 7},
    {"name": "Example 2", "args": (7, [2, 4]), "expect": 0},
    {"name": "Example 3", "args": (0, [5]), "expect": 1},
]

# Found by search: 13 coins with just over two billion combinations that make 2,206.
THIRTEEN = [18, 25, 34, 43, 48, 55, 73, 81, 94, 96, 106, 108, 111]

HIDDEN = [
    {"name": "coin bigger than the amount", "args": (3, [5]), "expect": 0},
    {"name": "one coin that divides the amount", "args": (12, [4]), "expect": 1},
    {"name": "the amount is one of the coins", "args": (5, [1, 5]), "expect": 2},
    {"name": "order doesn't matter", "args": (4, [1, 2, 3]), "expect": 4},
    {"name": "unsorted coins", "args": (10, [5, 2, 1]), "expect": 10},
    {"name": "no coin of 1", "args": (11, [3, 4, 5]), "expect": 2},
    {"name": "amount 0, several coins", "args": (0, [7, 3, 9]), "expect": 1},
    {"name": "the largest coin and amount", "args": (5000, [5000]), "expect": 1},
    {"name": "300 coins, only one fits", "args": (5000, list(range(4701, 5001))), "expect": 1},
    {"name": "coins with a common factor", "args": (99, [6, 9, 15])},
    # Without a memo the work is at least one step per combination, or per dead end.
    {
        "name": "two billion combinations",
        "args": (2206, THIRTEEN),
        "expect": 2023140073,
        "limit_ms": 500,
    },
    {
        "name": "even coins, odd amount",
        "args": (1999, list(range(2, 41, 2))),
        "expect": 0,
        "limit_ms": 500,
    },
    {
        "name": "everyday coins, amount 1,000",
        "args": (1000, [1, 2, 5, 10, 20, 50, 100, 200]),
        "expect": 321335886,
        "limit_ms": 500,
    },
]


def brute(amount, coins):
    """Choose how many of each coin to use; the count of the last coin is forced (small only)."""

    def count(i, left):
        if i == len(coins) - 1:
            return 1 if left % coins[i] == 0 else 0
        return sum(count(i + 1, left - k * coins[i]) for k in range(left // coins[i] + 1))

    return count(0, amount)


def naive(amount, coins):
    """The plain recursion without a memo: use coins[i] again, or move on to the next coin."""

    def ways(i, left):
        if left == 0:
            return 1
        if i == len(coins):
            return 0
        use = ways(i, left - coins[i]) if coins[i] <= left else 0
        return use + ways(i + 1, left)

    return ways(0, amount)


def random_cases(rng: random.Random):
    for _ in range(300):
        coins = rng.sample(range(1, 13), rng.randint(1, 4))
        yield rng.randint(0, 30), coins
