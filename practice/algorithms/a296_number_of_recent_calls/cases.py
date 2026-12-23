"""Tests for Number of Recent Calls. Expected results come from solution.py, checked against
Brute, which keeps every request and counts the recent ones on each ping."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "ops": [["RecentCounter"], ["ping", 500], ["ping", 1500], ["ping", 3500], ["ping", 3501]],
        "expect": [None, 1, 2, 3, 3],
    },
    {
        "name": "Example 2",
        "ops": [["RecentCounter"], ["ping", 100], ["ping", 200], ["ping", 9000], ["ping", 9001]],
        "expect": [None, 1, 2, 1, 2],
    },
]


def pings(times: list[int]) -> list:
    return [["RecentCounter"]] + [["ping", t] for t in times]


def random_times(n: int, seed: float, start: int = 1) -> list[int]:
    """n strictly increasing times: mostly short gaps, now and then a long one."""
    rng = random.Random(seed)
    times, t = [], start - 1
    for _ in range(n):
        t += rng.randint(1, 700) if rng.random() < 0.85 else rng.randint(2000, 4000)
        times.append(t)
    return times


def dense_times(n: int, seed: int) -> list[int]:
    """n requests one to three milliseconds apart: the window holds well over a thousand of
    them at a time, and the full history grows to n."""
    rng = random.Random(seed)
    times, t = [], 0
    for _ in range(n):
        t += rng.randint(1, 3)
        times.append(t)
    return times


HIDDEN = [
    {"name": "one request", "ops": pings([1])},
    {"name": "exactly 3,000 ms apart: both count", "ops": pings([1000, 4000])},
    {"name": "3,001 ms apart: the first has left", "ops": pings([1000, 4001])},
    {"name": "ten requests in ten milliseconds", "ops": pings(list(range(1, 11)))},
    {"name": "every request alone in its window", "ops": pings([1, 3002, 6003, 9004, 12005])},
    {
        "name": "one a second: the count levels off at 4",
        "ops": pings(list(range(1000, 10001, 1000))),
    },
    {
        "name": "a burst, a long gap, another burst",
        "ops": pings([10, 20, 30, 40, 50, 20000, 20001, 20002, 23001, 23002]),
    },
    {
        "name": "times near 10^9",
        "ops": pings([999_990_000, 999_992_000, 999_993_000, 999_996_000, 1_000_000_000]),
    },
    {"name": "500 random requests", "ops": pings(random_times(500, 1))},
    {"name": "7,000 requests 1 ms apart", "ops": pings(list(range(1, 7001))), "limit_ms": 100},
    {
        "name": "6,500 requests 1 to 3 ms apart",
        "ops": pings(dense_times(6_500, 296)),
        "limit_ms": 100,
    },
]


class Brute:
    """Obviously correct: keep every request, and count the recent ones on each ping."""

    def __init__(self):
        self.times = []

    def ping(self, t):
        self.times.append(t)
        return sum(1 for x in self.times if x >= t - 3000)


class Naive:
    """Keeps only the window, but rebuilds the whole list on every ping: O(window) per call,
    and the window can hold 3,001 requests."""

    def __init__(self):
        self.times = []

    def ping(self, t):
        self.times = [x for x in self.times if x >= t - 3000] + [t]
        return len(self.times)


def random_cases(rng: random.Random):
    for _ in range(200):
        yield pings(random_times(rng.randint(1, 30), rng.random(), rng.randint(1, 5000)))
