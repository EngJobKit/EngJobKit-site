"""Tests for Candy. Expected outputs come from solution.py, checked against brute(), which starts
everyone at 1 and fixes broken rules until none are left. brute() is also the slow approach the
time-limited tests must reject: on a long falling run it needs one sweep per child."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([2, 4, 3, 1],), "expect": 7},
    {"name": "Example 2", "args": ([3, 3, 3],), "expect": 3},
    {"name": "Example 3", "args": ([1, 3, 5, 5, 2],), "expect": 9},
]


def random_ratings(n: int, high: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(0, high) for _ in range(n)]


def lopsided_mountain(up: int, down: int) -> list[int]:
    """A climb of `up` children, then a longer descent of `down`: the peak's candy comes from
    the descent, and every fix-up sweep moves the descent's values only one step."""
    return list(range(1, up + 1)) + list(range(down + 1, 0, -1))


HIDDEN = [
    {"name": "one child", "args": ([5],), "expect": 1},
    {"name": "two equal ratings", "args": ([3, 3],), "expect": 2},
    {"name": "two rising ratings", "args": ([1, 2],), "expect": 3},
    {"name": "two falling ratings", "args": ([2, 1],), "expect": 3},
    {"name": "all equal", "args": ([4, 4, 4, 4],), "expect": 4},
    {"name": "rising", "args": ([1, 2, 3, 4, 5],), "expect": 15},
    {"name": "falling", "args": ([5, 4, 3, 2, 1],), "expect": 15},
    {"name": "a valley", "args": ([3, 2, 1, 2, 3],), "expect": 11},
    {"name": "the peak needs the longer slope", "args": ([1, 3, 4, 3, 2, 1],), "expect": 13},
    {"name": "a flat top resets to 1", "args": ([1, 3, 3, 3, 1],), "expect": 7},
    {"name": "equal neighbors on the way down", "args": ([1, 2, 2, 1],), "expect": 6},
    {"name": "zigzag with zeros", "args": ([0, 3, 0, 3, 0],), "expect": 7},
    {"name": "300 random ratings", "args": (random_ratings(300, 20, 281),)},
    {
        "name": "5,000 falling ratings",
        "args": (list(range(20_000, 15_000, -1)),),
        "expect": 12_502_500,
        "limit_ms": 500,
    },
    {
        "name": "a climb of 3,000, then a descent of 5,000",
        "args": (lopsided_mountain(3_000, 5_000),),
        "limit_ms": 500,
    },
]


def brute(ratings):
    """Start everyone at 1 and sweep, raising any child who breaks a rule to one more than the
    neighbor it must beat, until a sweep changes nothing. Each raise is forced: no valid
    handout gives that child less. So the first valid handout found is the smallest."""
    n = len(ratings)
    candies = [1] * n
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in (i - 1, i + 1):
                if 0 <= j < n and ratings[i] > ratings[j] and candies[i] <= candies[j]:
                    candies[i] = candies[j] + 1
                    changed = True
    return sum(candies)


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 10)
        # Few distinct values, so equal neighbors, runs and plateaus are all common.
        yield ([rng.randint(0, rng.choice([2, 4, 9])) for _ in range(n)],)
