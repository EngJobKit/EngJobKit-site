"""Tests for Car Fleet. Expected outputs come from solution.py, checked against brute(), which
compares every pair of cars with exact integer arithmetic (no floats).

The time-limited tests defeat naive(): sort, then compare each car with the slowest time among
all the cars ahead of it, taken with max() over a slice. That is O(n²) at C speed."""

import random

SHOWN = [
    {"name": "Example 1", "args": (20, [14, 2, 10, 5], [3, 6, 1, 2]), "expect": 2},
    {"name": "Example 2", "args": (12, [0, 6], [4, 2]), "expect": 1},
    {"name": "Example 3", "args": (10, [9, 6, 3, 0], [1, 2, 3, 4]), "expect": 4},
]


def random_road(n: int, seed: int) -> tuple[int, list[int], list[int]]:
    """n cars on a road n miles long, at every mile but in shuffled order, with speeds 1 to 9
    (small numbers keep the input under about 120 KB)."""
    rng = random.Random(seed)
    return n, rng.sample(range(n), n), [rng.randint(1, 9) for _ in range(n)]


def every_car_alone(n: int, seed: int) -> tuple[int, list[int], list[int]]:
    """n cars at the same speed: nobody ever catches up, so there are n fleets."""
    rng = random.Random(seed)
    return n, rng.sample(range(n), n), [1] * n


HIDDEN = [
    {"name": "one car", "args": (100, [37], [4]), "expect": 1},
    {"name": "the faster car is in front", "args": (10, [5, 0], [5, 1]), "expect": 2},
    {
        "name": "same speed: nobody catches up",
        "args": (50, [40, 30, 20, 10, 0], [7] * 5),
        "expect": 5,
    },
    {
        "name": "a slow car at the front holds everyone up",
        "args": (100, [90, 50, 30, 10, 0], [1, 9, 8, 9, 10]),
        "expect": 1,
    },
    {
        "name": "positions in no particular order",
        "args": (30, [3, 27, 12, 21, 8], [2, 1, 4, 3, 1]),
        "expect": 3,
    },
    {
        "name": "compare with the fleet's time, not the car just ahead",
        "args": (12, [10, 8, 0], [1, 4, 6]),
        "expect": 1,
    },
    {
        "name": "equal fractions meet at the destination",
        "args": (30, [20, 10], [3, 6]),
        "expect": 1,
    },
    {"name": "misses by a hair", "args": (1000, [999, 0], [1, 999]), "expect": 2},
    {
        "name": "times that differ by about one part in a trillion",
        "args": (10**6, [1, 2], [10**6, 999_999]),
        "expect": 2,
    },
    {
        "name": "the largest values, exactly equal times",
        "args": (10**6, [0, 500_000], [10**6, 500_000]),
        "expect": 1,
    },
    {
        "name": "a car at mile 0 and one just short of the destination",
        "args": (500, [0, 499], [1, 1]),
        "expect": 2,
    },
    {"name": "600 random cars", "args": random_road(600, 129)},
    {"name": "17,000 random cars", "args": random_road(17_000, 1290), "limit_ms": 500},
    {
        "name": "17,000 cars at one speed: every car its own fleet",
        "args": every_car_alone(17_000, 1291),
        "expect": 17_000,
        "limit_ms": 500,
    },
]


def brute(target, position, speed):
    """A car arrives no earlier than any car ahead of it, and is held up only by them. So it
    leads its own fleet exactly when every car ahead would arrive strictly earlier on an empty
    road. Times are compared as fractions: a/b < c/d is a*d < c*b."""
    n = len(position)
    fleets = 0
    for i in range(n):
        leads = True
        for j in range(n):
            # Car j is ahead and its time is at least car i's: car i catches up with it (or
            # with the fleet it is in).
            ahead = position[j] > position[i]
            if ahead and (target - position[j]) * speed[i] >= (target - position[i]) * speed[j]:
                leads = False
                break
        fleets += leads
    return fleets


def naive(target, position, speed):
    """Sort, then compare each car's time with the slowest of the cars ahead: max() over a
    slice is a C loop, but it still runs n²/2 times in all."""
    cars = sorted(zip(position, speed, strict=True), reverse=True)
    times = [(target - p) / s for p, s in cars]
    return sum(1 for i, t in enumerate(times) if i == 0 or t > max(times[:i]))


def random_cases(rng: random.Random):
    for _ in range(400):
        target = rng.choice([6, 12, 24, 60])  # small numbers make many equal times
        n = rng.randint(1, min(8, target))
        position = rng.sample(range(target), n)
        speed = [rng.choice([1, 2, 3, 4, 6]) for _ in range(n)]
        yield (target, position, speed)
