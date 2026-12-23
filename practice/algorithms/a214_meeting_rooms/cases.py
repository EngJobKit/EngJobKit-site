"""Tests for Meeting Rooms. Expected outputs come from solution.py, checked against brute().

The time-limited tests defeat brute(), which compares every pair of meetings: 6,000 meetings
make 18 million pairs. Both large inputs are a chain of back-to-back meetings in a scrambled
order, so a pairwise check finds no clash early; in the second one, the only clash is between
the last two meetings listed."""

import random


def back_to_back(n: int, seed: int) -> list[list[int]]:
    """[0, 2], [2, 4], [4, 6], ...: each meeting starts as the one before it ends. Shuffled."""
    out = [[2 * i, 2 * i + 2] for i in range(n)]
    random.Random(seed).shuffle(out)
    return out


def clash_listed_last(n: int, seed: int) -> list[list[int]]:
    """A back-to-back chain where one meeting is a time unit longer, so it overlaps the next
    one. Those two meetings are listed last."""
    out = back_to_back(n, seed)
    k = next(i for i, (start, _) in enumerate(out) if start == n)  # the meeting [n, n + 2]
    out[k][1] += 1  # now [n, n + 3], which overlaps [n + 2, n + 4]
    j = next(i for i, (start, _) in enumerate(out) if start == n + 2)
    a, b = out[k], out[j]
    out = [m for i, m in enumerate(out) if i not in (k, j)] + [a, b]
    return out


SHOWN = [
    {"name": "Example 1", "args": ([[9, 12], [13, 15], [11, 14]],), "expect": False},
    {"name": "Example 2", "args": ([[6, 8], [1, 3], [3, 6]],), "expect": True},
    {"name": "Example 3", "args": ([[4, 10], [5, 6]],), "expect": False},
]

HIDDEN = [
    {"name": "no meetings", "args": ([],), "expect": True},
    {"name": "one meeting", "args": ([[0, 1_000_000]],), "expect": True},
    {"name": "two touching meetings", "args": ([[5, 9], [1, 5]],), "expect": True},
    {"name": "overlapping by one unit", "args": ([[1, 5], [4, 9]],), "expect": False},
    {"name": "the same meeting twice", "args": ([[3, 7], [3, 7]],), "expect": False},
    {"name": "same start, different ends", "args": ([[2, 4], [2, 3]],), "expect": False},
    {"name": "already sorted, no clash", "args": ([[1, 2], [3, 4], [5, 6], [7, 8]],)},
    {"name": "reverse order, no clash", "args": ([[7, 8], [5, 6], [3, 4], [1, 2]],)},
    {
        "name": "a long meeting over gaps",
        "args": ([[1, 2], [3, 4], [5, 6], [0, 100], [7, 8]],),
        "expect": False,
    },
    {
        "name": "clash between the last two in time",
        "args": ([[50, 60], [10, 20], [30, 40], [59, 70], [0, 10]],),
        "expect": False,
    },
    {"name": "the largest times", "args": ([[999_999, 1_000_000], [0, 999_999]],)},
    {"name": "6,000 back-to-back meetings", "args": (back_to_back(6_000, 214),), "limit_ms": 500},
    {
        "name": "6,000 meetings, the clash listed last",
        "args": (clash_listed_last(6_000, 215),),
        "expect": False,
        "limit_ms": 500,
    },
]


def brute(intervals):
    """Compare every pair: two meetings clash when each starts before the other ends. O(n²), the
    approach the large tests reject."""
    for i in range(len(intervals)):
        start, end = intervals[i]
        if any(start < e and s < end for s, e in intervals[i + 1 :]):
            return False
    return True


def random_cases(rng: random.Random):
    for _ in range(300):
        intervals = []
        for _ in range(rng.randint(0, 6)):
            start = rng.randint(0, 20)
            intervals.append([start, start + rng.randint(1, 5)])
        yield (intervals,)
