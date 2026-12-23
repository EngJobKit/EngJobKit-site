"""Tests for Gas Station. Expected outputs come from solution.py, checked against brute(), which
drives the loop from every start. The problem promises at most one start works, so brute() and
the generators below check that every test keeps that promise."""

import random
from itertools import accumulate

SHOWN = [
    {"name": "Example 1", "args": ([1, 5, 2, 3], [3, 1, 4, 2]), "expect": 1},
    {"name": "Example 2", "args": ([3, 1, 2], [2, 3, 2]), "expect": -1},
    {"name": "Example 3", "args": ([0, 2, 1, 6], [2, 3, 2, 1]), "expect": 3},
]


def valid_starts(gas, cost):
    """Every start that works, in O(n). With P the running sum of gains (P[0] = 0, P[n] the
    total), a trip from s has P[k] - P[s] in the tank after the stations before k (k > s), and
    total + P[k] - P[s] after wrapping round (k <= s). Both must stay at 0 or more."""
    n = len(gas)
    prefix = [0, *accumulate(g - c for g, c in zip(gas, cost, strict=True))]
    total = prefix[n]
    lowest_after = prefix[:]  # lowest_after[k] = min(prefix[k:])
    for k in range(n - 1, -1, -1):
        lowest_after[k] = min(prefix[k], lowest_after[k + 1])
    starts, lowest_before = [], prefix[0]  # lowest_before = min(prefix[: s + 1])
    for s in range(n):
        lowest_before = min(lowest_before, prefix[s])
        if lowest_after[s] >= prefix[s] and total + lowest_before >= prefix[s]:
            starts.append(s)
    return starts


def checked(gas, cost):
    assert len(valid_starts(gas, cost)) == 1, "a test must have exactly one valid start"
    return gas, cost


def last_gasp(n: int, seed: int) -> tuple[list[int], list[int]]:
    """Gains of +1 at stations 0 to n - 5, three stations that together burn one more than all of
    those gained, and +1 at the last station, which is the only start that works. A trip from any
    other station drives nearly the whole way round before it runs dry."""
    rng = random.Random(seed)
    gas, cost = [], []
    climbing = n - 4
    for _ in range(climbing):
        c = rng.randint(0, 8)
        gas.append(c + 1)
        cost.append(c)
    deficit = climbing + 1
    for k in range(3):
        g = rng.randint(0, 8)
        gas.append(g)
        cost.append(g + deficit // 3 + (k < deficit % 3))
    gas.append(1)
    cost.append(0)
    return checked(gas, cost)


def balanced(n: int, seed: int) -> tuple[list[int], list[int]]:
    """Random gains that add up to exactly 0, adjusted so the running sum has one lowest point,
    then rotated so the station after it, the only valid start, is near the end."""
    rng = random.Random(seed)
    half = [rng.randint(1, 9) for _ in range(n // 2)]
    gains = half + [-g for g in half] + [0] * (n % 2)
    rng.shuffle(gains)
    prefix = [0, *accumulate(gains)][:n]
    low = min(prefix)
    first = prefix.index(low)
    for k in range(first + 1, n):
        if prefix[k] == low:  # lift a tied lowest point by one, keeping the total at 0
            gains[k - 1] += 1
            gains[k] -= 1
    shift = (first - (n - n // 20)) % n
    gains = gains[shift:] + gains[:shift]
    gas, cost = [], []
    for g in gains:
        base = rng.randint(0, 5)
        gas.append(base + max(g, 0))
        cost.append(base + max(-g, 0))
    return checked(gas, cost)


HIDDEN = [
    {"name": "one station with gas to spare", "args": ([5], [3]), "expect": 0},
    {"name": "one station, one unit short", "args": ([2], [3]), "expect": -1},
    {"name": "one station, exactly enough", "args": ([4], [4]), "expect": 0},
    {"name": "the answer is station 0", "args": ([4, 1, 2], [1, 2, 3]), "expect": 0},
    {"name": "the loop gains exactly nothing", "args": ([1, 4, 1, 2], [3, 1, 2, 2]), "expect": 1},
    {"name": "the loop is one unit short", "args": ([3, 3, 3], [3, 4, 3]), "expect": -1},
    {"name": "the most gas is the wrong start", "args": ([1, 9, 1, 6], [2, 3, 8, 2]), "expect": 3},
    {
        "name": "every other start runs dry at the same station",
        "args": ([2, 2, 2, 0, 2], [1, 1, 1, 4, 1]),
        "expect": 4,
    },
    {"name": "three false starts", "args": ([1, 3, 0, 2, 1, 5], [2, 1, 3, 1, 3, 1]), "expect": 5},
    {
        "name": "the tank is exactly empty on arrival back",
        "args": ([2, 1, 0], [0, 0, 3]),
        "expect": 0,
    },
    {"name": "the largest amounts", "args": ([10_000, 0], [0, 10_000]), "expect": 0},
    {"name": "a short loop of 300 stations", "args": balanced(300, 2760)},
    {
        "name": "10,000 stations, every wrong start nearly makes it",
        "args": last_gasp(10_000, 276),
        "expect": 9_999,
        "limit_ms": 500,
    },
    {
        "name": "10,000 stations with random gains",
        "args": balanced(10_000, 277),
        "limit_ms": 500,
    },
]


def brute(gas, cost):
    """Drive the whole loop from every start; refuse a test where two starts work."""
    n = len(gas)
    works = []
    for s in range(n):
        tank = 0
        for k in range(n):
            i = (s + k) % n
            tank += gas[i] - cost[i]
            if tank < 0:
                break
        else:
            works.append(s)
    if len(works) > 1:
        raise ValueError(f"starts {works} all work; the problem promises at most one")
    return works[0] if works else -1


def naive(gas, cost):
    """Every start, at its fastest in Python: skip a start whose own station loses gas, and let
    the built-in accumulate() give the tank after each leg of the rotated loop. O(n²)."""
    gains = [g - c for g, c in zip(gas, cost, strict=True)]
    if sum(gains) < 0:
        return -1
    for s in range(len(gains)):
        if gains[s] >= 0 and min(accumulate(gains[s:] + gains[:s])) >= 0:
            return s
    return -1


def random_cases(rng: random.Random):
    made = 0
    while made < 300:
        n = rng.randint(1, 8)
        gas = [rng.randint(0, 6) for _ in range(n)]
        cost = [rng.randint(0, 6) for _ in range(n)]
        if len(valid_starts(gas, cost)) <= 1:  # keep the promise: at most one start works
            made += 1
            yield (gas, cost)
