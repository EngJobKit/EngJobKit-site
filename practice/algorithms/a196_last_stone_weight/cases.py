"""Tests for Last Stone Weight. Expected outputs come from solution.py, checked against brute()
(sort, smash the two largest, repeat)."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 8, 4, 1, 5],), "expect": 1},
    {"name": "Example 2", "args": ([10, 4, 4, 2],), "expect": 0},
    {"name": "Example 3", "args": ([9],), "expect": 9},
]


def random_pile(n: int, top: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(1, top) for _ in range(n)]


def odd_and_even(n: int, top: int, seed: int) -> list[int]:
    """Half odd weights, half even, sorted heaviest first: an odd and an even stone never
    destroy each other, so many turns leave a remainder behind."""
    rng = random.Random(seed)
    odd = [rng.randrange(1, top, 2) for _ in range(n // 2)]
    even = [rng.randrange(2, top + 1, 2) for _ in range(n - n // 2)]
    return sorted(odd + even, reverse=True)


HIDDEN = [
    {"name": "two equal stones", "args": ([6, 6],), "expect": 0},
    {"name": "two different stones", "args": ([1, 1000],), "expect": 999},
    {"name": "three equal stones", "args": ([5, 5, 5],), "expect": 5},
    {"name": "four equal stones", "args": ([7, 7, 7, 7],), "expect": 0},
    {"name": "one heavy stone and light ones", "args": ([1000, 1, 1, 1, 1],), "expect": 996},
    {"name": "sorted ascending", "args": (list(range(1, 11)),)},
    {"name": "sorted descending", "args": (list(range(12, 0, -1)),)},
    {"name": "a remainder becomes the heaviest", "args": ([20, 2, 9, 9],), "expect": 0},
    {"name": "the last stone is a remainder", "args": ([2, 2, 1, 7, 3],)},
    {"name": "heaviest weights", "args": ([1000, 999, 1000, 998],)},
    {"name": "60 random stones", "args": (random_pile(60, 1000, 7),)},
    {"name": "30,000 random stones", "args": (random_pile(30_000, 100, 11),), "limit_ms": 200},
    {
        "name": "30,000 stones, heaviest first",
        "args": (odd_and_even(30_000, 100, 12),),
        "limit_ms": 200,
    },
]


def brute(stones):
    """Play the game with a sorted list: the two heaviest are always at the end."""
    pile = sorted(stones)
    while len(pile) > 1:
        y = pile.pop()
        x = pile.pop()
        if y != x:
            pile.append(y - x)
            pile.sort()
    return pile[0] if pile else 0


def naive(stones):
    """Re-sort the pile every turn and take the two largest off the end. Timsort handles a sorted
    list plus one new value in about O(n), so this is O(n²) in all: the large tests must reject
    it. (Scanning for the two heaviest with max() and remove() is also O(n²), and slower.)"""
    pile = list(stones)
    while len(pile) > 1:
        pile.sort()
        y = pile.pop()
        x = pile.pop()
        if y != x:
            pile.append(y - x)
    return pile[0] if pile else 0


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 12)
        top = rng.choice([3, 10, 1000])
        yield ([rng.randint(1, top) for _ in range(n)],)
