"""Tests for LRU Cache. Expected results come from solution.py, checked against Brute, which
keeps the keys in a list in order of use."""

import random


def new(capacity: int) -> list:
    return ["LRUCache", capacity]


def put(key: int, value: int) -> list:
    return ["put", key, value]


def get(key: int) -> list:
    return ["get", key]


SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            new(2),
            put(5, 50),
            put(8, 80),
            get(5),
            put(3, 30),
            get(8),
            get(3),
            put(9, 90),
            get(5),
            get(3),
            get(9),
        ],
        "expect": [None, None, None, 50, None, -1, 30, None, -1, 30, 90],
    },
    {
        "name": "Example 2",
        "ops": [new(2), put(4, 7), put(6, 1), put(4, 9), put(2, 5), get(4), get(6), get(2)],
        "expect": [None, None, None, None, None, 9, -1, 5],
    },
    {
        "name": "Example 3",
        "ops": [new(1), put(7, 3), get(7), put(8, 4), get(7), get(8)],
        "expect": [None, None, 3, None, -1, 4],
    },
]


def random_calls(n: int, seed: float, capacity: int, keys: int) -> list:
    """n calls on keys 0 to keys - 1: about half gets (some of missing keys), half puts (some
    updates, some evictions)."""
    rng = random.Random(seed)
    ops = [new(capacity)]
    for _ in range(n):
        key = rng.randrange(keys)
        ops.append(get(key) if rng.random() < 0.5 else put(key, rng.randint(0, 100)))
    return ops


def full_then_new_keys(capacity: int, new_keys: int) -> list:
    """Fill the cache, then put only new keys, so every put evicts. Finding the least recently
    used entry by scanning costs the whole capacity every time."""
    rng = random.Random(301)
    ops = [new(capacity)]
    ops += [put(k, rng.randint(0, 9)) for k in range(capacity + new_keys)]
    return ops


def reads_between_evictions(capacity: int, rounds: int) -> list:
    """Fill the cache, then rounds of: read a recently used key, put a new one (evicting)."""
    rng = random.Random(3010)
    ops = [new(capacity)] + [put(k, rng.randint(0, 9)) for k in range(capacity)]
    for r in range(rounds):
        newest = capacity + r - 1
        ops += [get(newest - rng.randint(0, capacity // 4)), put(newest + 1, rng.randint(0, 9))]
    return ops


HIDDEN = [
    {"name": "get from an empty cache", "ops": [new(3), get(1), get(0)]},
    {
        "name": "capacity 1, the same key updated",
        "ops": [new(1), put(2, 1), put(2, 2), get(2), put(2, 3), get(2)],
    },
    {
        "name": "an update when full evicts nothing",
        "ops": [new(2), put(1, 1), put(2, 2), put(1, 10), put(2, 20), get(1), get(2)],
    },
    {
        "name": "a get saves a key from eviction",
        "ops": [new(3), put(1, 1), put(2, 2), put(3, 3), get(1), put(4, 4)]
        + [get(2), get(1), get(3), get(4)],
    },
    {
        "name": "an evicted key put back",
        "ops": [new(2), put(1, 1), put(2, 2), put(3, 3), get(1), put(1, 11), get(2), get(1)],
    },
    {
        "name": "key 0 and value 0",
        "ops": [new(2), put(0, 0), get(0), put(1, 0), get(1), put(2, 5), get(0), get(1)],
    },
    {
        "name": "a get of a missing key changes nothing",
        "ops": [new(2), put(1, 1), put(2, 2), get(9), put(3, 3), get(1), get(2), get(3)],
    },
    {
        "name": "a run of evictions",
        "ops": [new(3)] + [put(k, k * 10) for k in range(8)] + [get(k) for k in range(8)],
    },
    {"name": "300 random calls, capacity 5", "ops": random_calls(300, 1, 5, 12)},
    {"name": "2,000 random calls, capacity 50", "ops": random_calls(2_000, 2, 50, 120)},
    {
        "name": "capacity 300, then 600 reads and evictions",
        "ops": reads_between_evictions(300, 600),
    },
    {
        "name": "capacity 3,000, then 3,500 new keys",
        "ops": full_then_new_keys(3_000, 3_500),
        "limit_ms": 80,
    },
]


class Brute:
    """Obviously correct: a dict of values, and a list of keys in order of use."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.values = {}
        self.order = []  # least recently used first

    def get(self, key):
        if key not in self.values:
            return -1
        self.order.remove(key)
        self.order.append(key)
        return self.values[key]

    def put(self, key, value):
        if key in self.values:
            self.order.remove(key)
        elif len(self.values) == self.capacity:
            del self.values[self.order.pop(0)]
        self.values[key] = value
        self.order.append(key)


class Naive:
    """The tempting shortcut: stamp each key with the time of its last use, and when the cache
    is full, scan for the oldest stamp. O(1) except that every eviction is O(capacity)."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.values = {}
        self.used = {}
        self.clock = 0

    def get(self, key):
        if key not in self.values:
            return -1
        self.clock += 1
        self.used[key] = self.clock
        return self.values[key]

    def put(self, key, value):
        if key not in self.values and len(self.values) == self.capacity:
            oldest = min(self.used, key=self.used.get)
            del self.values[oldest], self.used[oldest]
        self.clock += 1
        self.values[key] = value
        self.used[key] = self.clock


def random_cases(rng: random.Random):
    for _ in range(200):
        capacity = rng.randint(1, 4)
        yield random_calls(rng.randint(1, 30), rng.random(), capacity, rng.randint(2, 8))
