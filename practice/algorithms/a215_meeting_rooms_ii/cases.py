"""Tests for Meeting Rooms II. Expected outputs come from solution.py, checked against brute().

The time-limited tests defeat brute(), which counts the meetings running at each start time:
O(n²), 36 million checks for 6,000 meetings. The second large test has every meeting running at
once at the end, which also defeats a list of rooms scanned for a free one (O(n · rooms))."""

import random


def short_meetings(n: int, seed: int) -> list[list[int]]:
    """n short random meetings in a day of 10,000 time units: many overlaps, few rooms."""
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        start = rng.randint(0, 9_950)
        out.append([start, start + rng.randint(1, 50)])
    return out


def all_at_once(n: int, seed: int) -> list[list[int]]:
    """Meeting i starts at time i and all of them run until 9,999: n rooms. Scrambled."""
    out = [[i, 9_999] for i in range(n)]
    random.Random(seed).shuffle(out)
    return out


SHOWN = [
    {"name": "Example 1", "args": ([[4, 8], [1, 10], [9, 12], [2, 5], [5, 9]],), "expect": 3},
    {"name": "Example 2", "args": ([[10, 20], [20, 30], [0, 10]],), "expect": 1},
    {"name": "Example 3", "args": ([[2, 3], [2, 3], [2, 3], [1, 4]],), "expect": 4},
]

HIDDEN = [
    {"name": "one meeting", "args": ([[0, 1_000_000]],), "expect": 1},
    {"name": "two apart", "args": ([[5, 6], [1, 2]],), "expect": 1},
    {"name": "two overlapping", "args": ([[1, 5], [4, 9]],), "expect": 2},
    {"name": "nested", "args": ([[1, 20], [2, 19], [3, 18], [4, 17]],), "expect": 4},
    {
        "name": "a room freed and reused at once",
        "args": ([[1, 4], [2, 4], [4, 6], [4, 7], [3, 5]],),
        "expect": 3,
    },
    {"name": "a long meeting over short ones", "args": ([[0, 50], [1, 2], [3, 4], [5, 6]],)},
    {
        "name": "busiest at the end",
        "args": ([[1, 2], [3, 4], [5, 6], [10, 20], [11, 20], [12, 20], [13, 20]],),
        "expect": 4,
    },
    {"name": "same start, different ends", "args": ([[1, 2], [1, 3], [1, 4], [1, 5]],)},
    {"name": "a relay of 40 meetings", "args": ([[i, i + 1] for i in range(40)],), "expect": 1},
    {"name": "the largest times", "args": ([[0, 1_000_000], [999_999, 1_000_000], [1, 2]],)},
    {"name": "6,000 short meetings", "args": (short_meetings(6_000, 215),), "limit_ms": 500},
    {"name": "6,000 meetings at once", "args": (all_at_once(6_000, 216),), "limit_ms": 500},
]


def brute(intervals):
    """The rooms needed is the most meetings running at once, and that count only rises when a
    meeting starts: count the meetings running at each start time. O(n²)."""
    return max(sum(1 for s, e in intervals if s <= t < e) for t, _ in intervals)


def random_cases(rng: random.Random):
    for _ in range(300):
        intervals = []
        for _ in range(rng.randint(1, 9)):
            start = rng.randint(0, 12)
            intervals.append([start, start + rng.randint(1, 6)])
        yield (intervals,)
