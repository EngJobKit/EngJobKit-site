"""Tests for Dota2 Senate. Expected outputs come from solution.py. brute() plays the game out
exactly (every possible removal, best play for both parties) when there are at most 10 senators,
and otherwise simulates the greedy rule turn by turn."""

import random
from functools import cache

SHOWN = [
    {"name": "Example 1", "args": ("DRR",), "expect": "Radiant"},
    {"name": "Example 2", "args": ("RRDDD",), "expect": "Radiant"},
    {"name": "Example 3", "args": ("RDDDR",), "expect": "Dire"},
]


def mixed(n: int, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice("RD") for _ in range(n))


HIDDEN = [
    {"name": "one Radiant senator", "args": ("R",), "expect": "Radiant"},
    {"name": "one Dire senator", "args": ("D",), "expect": "Dire"},
    {"name": "only one party", "args": ("RRRR",), "expect": "Radiant"},
    {"name": "one each, Dire first", "args": ("DR",), "expect": "Dire"},
    {"name": "alternating, Radiant first", "args": ("RDRD",), "expect": "Radiant"},
    {"name": "the minority acts first and wins", "args": ("DDRRR",), "expect": "Dire"},
    {"name": "the next opponent wraps around", "args": ("RRDDDDR",), "expect": "Dire"},
    {"name": "Dire at both ends", "args": ("DRRRRD",), "expect": "Radiant"},
    {"name": "five against six", "args": ("RRRRRDDDDDD",), "expect": "Radiant"},
    {"name": "eight senators, mixed", "args": ("DRDRDRRD",), "expect": "Dire"},
    {"name": "400 random senators", "args": (mixed(400, 649),)},
    {
        "name": "90,000 senators, one block of Dire then one of Radiant",
        "args": ("D" * 44_999 + "R" * 45_001,),
        "expect": "Dire",
        "limit_ms": 500,
    },
    # Correctness only: naive() spends its O(n²) in C (list.index and del), and on a random mix
    # it finishes too close to any limit. The block test above is the one that rejects it.
    {"name": "90,000 random senators", "args": (mixed(90_000, 6490),)},
]


def simulate(senate: str) -> str:
    """The greedy rule played turn by turn: each senator removes the next opponent to act,
    scanning forward and wrapping around. O(n) per turn."""
    n = len(senate)
    out = [False] * n
    while True:
        for i in range(n):
            if out[i]:
                continue
            order = ((i + step) % n for step in range(1, n))
            j = next((k for k in order if not out[k] and senate[k] != senate[i]), None)
            if j is None:
                return "Radiant" if senate[i] == "R" else "Dire"
            out[j] = True


def brute(senate):
    """Best play for both parties, found by trying every removal on every turn (minimax over
    the set of senators still voting and whose turn it is). Exponential, so only up to 10
    senators; beyond that, the greedy rule simulated directly."""
    n = len(senate)
    if n > 10:
        return simulate(senate)

    def next_turn(mask: int, i: int) -> int:
        k = (i + 1) % n
        while not mask >> k & 1:
            k = (k + 1) % n
        return k

    @cache
    def winner(mask: int, i: int) -> str:
        """The party that wins when the senators in mask still vote and it is senator i's turn."""
        me = senate[i]
        voters = [j for j in range(n) if mask >> j & 1]
        if all(senate[j] == me for j in voters):
            return me
        for j in voters:
            if j != i:
                rest = mask & ~(1 << j)
                if winner(rest, next_turn(rest, i)) == me:
                    return me
        return "D" if me == "R" else "R"

    return "Radiant" if winner((1 << n) - 1, 0) == "R" else "Dire"


def naive(senate):
    """The rules played out on a list: find the next opponent with list.index (wrapping around)
    and delete them. Each deletion shifts the rest of the list: O(n²)."""
    s = list(senate)
    i = 0
    while True:
        me = s[i]
        other = "D" if me == "R" else "R"
        if other not in s:
            return "Radiant" if me == "R" else "Dire"
        try:
            j = s.index(other, i + 1)
        except ValueError:
            j = s.index(other)
        del s[j]
        if j < i:
            i -= 1
        i = (i + 1) % len(s)


def random_cases(rng: random.Random):
    for _ in range(300):
        yield ("".join(rng.choice("RD") for _ in range(rng.randint(1, 10))),)
    for _ in range(50):
        yield ("".join(rng.choice("RD") for _ in range(rng.randint(11, 40))),)
