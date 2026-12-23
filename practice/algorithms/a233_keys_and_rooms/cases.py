"""Tests for Keys and Rooms. Expected outputs come from solution.py, checked against brute(), which
goes through the rooms in order again and again, taking the keys from every room it can open,
until a pass finds no new key.

That repeated pass is also the plausible slow approach the time-limited tests reject. They hide a
chain of 1,000 rooms whose keys point backwards (room 0 holds the key to room 9999, which holds the
key to 9998, and so on), so each pass over the 10,000 rooms opens just one more room of the chain:
about 10 million steps, where one search from room 0 takes 20,000. The chain is 1,000 rooms long,
so a recursive search stays within the stack limits of Java and C++ in the browser."""

import random


def backward_chain(n, chain, seed, lock_one=False):
    """Room 0, then rooms n-1, n-2, ... down to n-chain+1 form a chain: each holds the key to the
    next. The other rooms are spread over the chain rooms, whose keys they are, along with a few
    keys to rooms already open. With lock_one, the key to one room is left out entirely."""
    rng = random.Random(seed)
    path = [0] + list(range(n - 1, n - chain, -1))
    others = list(range(1, n - chain + 1))
    rng.shuffle(others)
    rooms = [[] for _ in range(n)]
    owner = {}  # the position on the path of the room holding each other room's key
    per_room = len(others) // len(path)
    for i, room in enumerate(path):
        rooms[room] = others[i * per_room : (i + 1) * per_room]
        owner.update(dict.fromkeys(rooms[room], i))
        if i + 1 < len(path):
            rooms[room].append(path[i + 1])
    rooms[path[-1]] += others[len(path) * per_room :]  # any left over
    owner.update(dict.fromkeys(others[len(path) * per_room :], len(path) - 1))
    for room in rng.sample(others, len(others) // 10):
        # A key to a chain room that is already open by the time this room opens: extra keys
        # to read, but no shortcut along the chain.
        rooms[room].append(path[rng.randrange(owner[room] + 1)])
    if lock_one:
        hidden = others[len(others) // 2]
        for keys in rooms:
            if hidden in keys:
                keys.remove(hidden)
    for keys in rooms:
        rng.shuffle(keys)
    return rooms


SHOWN = [
    {"name": "Example 1", "args": ([[2], [], [3, 1], []],), "expect": True},
    {"name": "Example 2", "args": ([[1, 2], [0], [1], [4], [3]],), "expect": False},
    {"name": "Example 3", "args": ([[0, 1], [1], [2]],), "expect": False},
]

HIDDEN = [
    {"name": "two rooms, the key in room 0", "args": ([[1], []],), "expect": True},
    {"name": "two rooms, no keys", "args": ([[], []],), "expect": False},
    {"name": "room 0 holds only its own key", "args": ([[0], [1]],), "expect": False},
    {"name": "room 0 holds every key", "args": ([[4, 3, 2, 1], [], [], [], []],), "expect": True},
    {"name": "each room holds the next key", "args": ([[1], [2], [3], [4], []],), "expect": True},
    {"name": "the keys lead backwards", "args": ([[4], [], [1], [2], [3]],), "expect": True},
    {
        "name": "duplicate keys, and one room still locked",
        "args": ([[1, 1, 2], [2, 0, 2], [1, 1], []],),
        "expect": False,
    },
    {
        "name": "the last room's key is reachable only at the very end",
        "args": ([[3], [5], [], [2, 4], [1], []],),
        "expect": True,
    },
    {
        "name": "every room holds every key",
        "args": ([list(range(6)) for _ in range(6)],),
        "expect": True,
    },
    {
        "name": "1,000 rooms, keys in a chain backwards",
        "args": ([[999], [0]] + [[k - 1] for k in range(2, 1000)],),
        "expect": True,
    },
    {
        "name": "10,000 rooms, a backwards chain of 1,000",
        "args": (backward_chain(10_000, 1000, 1),),
        "expect": True,
        "limit_ms": 200,
    },
    {
        "name": "10,000 rooms, a backwards chain of 1,000, one room locked",
        "args": (backward_chain(10_000, 1000, 2, lock_one=True),),
        "expect": False,
        "limit_ms": 200,
    },
]


def brute(rooms):
    """Go through the rooms in order, taking the keys from every room that is open, and repeat
    until a whole pass finds no new key. Correct, but a backwards chain needs one pass per room."""
    opened = {0}
    changed = True
    while changed:
        changed = False
        for room in range(len(rooms)):
            if room in opened:
                for key in rooms[room]:
                    if key not in opened:
                        opened.add(key)
                        changed = True
    return len(opened) == len(rooms)


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(2, 8)
        rooms = [
            [rng.randrange(n) for _ in range(rng.choice((0, 0, 1, 1, 2, 3)))] for _ in range(n)
        ]
        yield (rooms,)
