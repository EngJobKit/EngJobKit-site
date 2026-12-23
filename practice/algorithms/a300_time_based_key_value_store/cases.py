"""Tests for Time Based Key-Value Store. Expected results come from solution.py, checked against
Brute, which scans every set call made so far on each get."""

import random

NEW = ["TimeMap"]


def put(key: str, value: str, timestamp: int) -> list:
    return ["set", key, value, timestamp]


def get(key: str, timestamp: int) -> list:
    return ["get", key, timestamp]


SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            NEW,
            put("color", "red", 5),
            get("color", 5),
            get("color", 8),
            put("color", "blue", 10),
            get("color", 9),
            get("color", 10),
            get("color", 4),
        ],
        "expect": [None, None, "red", "red", None, "red", "blue", ""],
    },
    {
        "name": "Example 2",
        "ops": [
            NEW,
            put("a", "x", 1),
            put("b", "y", 2),
            put("a", "z", 3),
            get("a", 2),
            get("b", 3),
            get("c", 3),
            get("a", 100),
        ],
        "expect": [None, None, None, None, "x", "y", "", "z"],
    },
]


def random_calls(n: int, seed: float, keys: str = "abc") -> list:
    """n calls on a few keys: sets with growing timestamps, gets at any time up to a little
    past the latest set, on keys that may not exist yet."""
    rng = random.Random(seed)
    ops, t = [NEW], 0
    for _ in range(n):
        if rng.random() < 0.45:
            t += rng.randint(1, 5)
            ops.append(put(rng.choice(keys), rng.choice(["p", "q", "r", "s"]), t))
        else:
            ops.append(get(rng.choice(keys), rng.randint(1, t + 5)))
    return ops


def early_gets(sets: int, gets: int, first: int, asked: tuple[int, int], seed: int) -> list:
    """One key set many times from timestamp `first` on, then gets of times in `asked`, early
    or before the first set. Walking back from the newest entry passes almost every entry
    before it finds the answer."""
    rng = random.Random(seed)
    ops = [NEW] + [put("k", rng.choice("abcdefgh"), first + t) for t in range(sets)]
    return ops + [get("k", rng.randint(*asked)) for _ in range(gets)]


HIDDEN = [
    {"name": "get from an empty map", "ops": [NEW, get("a", 1), get("a", 10000000)]},
    {
        "name": "exactly at each timestamp",
        "ops": [NEW, put("k", "one", 1), put("k", "two", 2), put("k", "three", 3)]
        + [get("k", 1), get("k", 2), get("k", 3)],
    },
    {
        "name": "between, before and after the timestamps",
        "ops": [NEW, put("k", "v1", 10), put("k", "v2", 20), put("k", "v3", 30)]
        + [get("k", 15), get("k", 25), get("k", 9), get("k", 1), get("k", 31), get("k", 99999)],
    },
    {
        "name": "keys set in turn",
        "ops": [NEW, put("a", "a1", 1), put("b", "b1", 2), put("a", "a2", 3), put("b", "b2", 4)]
        + [get("a", 2), get("a", 4), get("b", 1), get("b", 3), get("b", 4)],
    },
    {
        "name": "the same value at several times",
        "ops": [NEW, put("k", "same", 2), put("k", "same", 4), put("k", "diff", 6)]
        + [get("k", 3), get("k", 5), get("k", 7)],
    },
    {
        "name": "a key that is never set",
        "ops": [NEW, put("present", "v", 5), get("absent", 5), get("present", 5)],
    },
    {
        "name": "gets before any value of the key, after other keys were set",
        "ops": [NEW, put("x", "early", 1), put("y", "late", 50), get("y", 49), get("x", 49)],
    },
    {
        "name": "long keys and values, timestamps near 10^7",
        "ops": [NEW, put("k" * 100, "v" * 100, 9_999_998), put("k" * 100, "w" * 100, 10_000_000)]
        + [get("k" * 100, 9_999_999), get("k" * 100, 10_000_000), get("k" * 99, 10_000_000)],
    },
    {"name": "300 random calls", "ops": random_calls(300, 1)},
    {
        "name": "2,000 random calls on 20 keys",
        "ops": random_calls(2_000, 2, "abcdefghijklmnopqrst"),
    },
    {
        "name": "2,500 sets of one key, then 3,300 gets of early times",
        "ops": early_gets(2_500, 3_300, 1, (1, 50), 300),
        "limit_ms": 80,
    },
    {
        "name": "2,500 sets of one key, then 3,300 gets before the first",
        "ops": early_gets(2_500, 3_300, 100, (1, 99), 3000),
        "limit_ms": 80,
    },
]


class Brute:
    """Obviously correct: keep every set call, and on each get scan them all."""

    def __init__(self):
        self.entries = []

    def set(self, key, value, timestamp):
        self.entries.append((key, value, timestamp))

    def get(self, key, timestamp):
        best, answer = 0, ""
        for k, v, t in self.entries:
            if k == key and best < t <= timestamp:
                best, answer = t, v
        return answer


class Naive:
    """Keeps each key's history in order, but looks for the answer by walking back from the
    newest entry: O(n) when the requested time is early."""

    def __init__(self):
        self.history = {}

    def set(self, key, value, timestamp):
        self.history.setdefault(key, []).append((timestamp, value))

    def get(self, key, timestamp):
        for t, v in reversed(self.history.get(key, [])):
            if t <= timestamp:
                return v
        return ""


def random_cases(rng: random.Random):
    for _ in range(200):
        yield random_calls(rng.randint(1, 30), rng.random(), rng.choice(["a", "ab", "abcd"]))
