"""Tests for Hand of Straights. Expected outputs come from solution.py, checked against brute(),
which tries every group the first card could belong to."""

import random
from functools import cache

SHOWN = [
    {"name": "Example 1", "args": ([5, 3, 4, 10, 9, 11], 3), "expect": True},
    {"name": "Example 2", "args": ([1, 2, 2, 3, 4, 4], 3), "expect": False},
    {"name": "Example 3", "args": ([4, 6, 5, 6, 5, 7], 2), "expect": True},
]


def stacked(copies: int, size: int, seed: int) -> list[int]:
    """`copies` copies of each number from 100 to 100 + size - 1, shuffled, with groups of
    `size`: True. Every group needs one card of each number, so code that removes cards from a
    sorted list scans past the copies of the smaller numbers each time."""
    hand = [100 + v for v in range(size) for _ in range(copies)]
    random.Random(seed).shuffle(hand)
    return hand


def broken_run(n: int, seed: int) -> list[int]:
    """n different numbers 10,000 to 10,000 + n - 1, shuffled, except the largest is one too
    high: groups of 4 work until the very last one, which has a gap. False."""
    hand = list(range(10_000, 10_000 + n))
    hand[-1] += 1
    random.Random(seed).shuffle(hand)
    return hand


HIDDEN = [
    {"name": "groups of one", "args": ([7, 7, 3], 1), "expect": True},
    {"name": "the hand is one group", "args": ([3, 1, 2], 3), "expect": True},
    {"name": "can't split evenly", "args": ([1, 2, 3, 4], 3), "expect": False},
    {"name": "a group can't repeat a number", "args": ([1, 1, 2, 2], 4), "expect": False},
    {"name": "duplicates in separate groups", "args": ([2, 2, 3, 3], 2), "expect": True},
    {"name": "two runs with a gap between", "args": ([1, 2, 4, 5], 2), "expect": True},
    {"name": "no two cards are neighbors", "args": ([1, 3, 5, 7], 2), "expect": False},
    {"name": "overlapping groups", "args": ([1, 2, 2, 3, 3, 4], 3), "expect": True},
    {
        "name": "only the last group is broken",
        "args": ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13], 4),
        "expect": False,
    },
    {"name": "zeros", "args": ([0, 0, 1, 1], 2), "expect": True},
    {
        "name": "the largest numbers",
        "args": ([999_999_999, 1_000_000_000, 999_999_998, 0, 2, 1], 3),
        "expect": True,
    },
    {
        "name": "20,000 cards, 25 copies of each number",
        "args": (stacked(25, 800, 277), 800),
        "limit_ms": 200,
    },
    {
        "name": "14,000 different numbers",
        "args": (broken_run(14_000, 278), 4),
        "expect": False,
        "limit_ms": 200,
    },
]


def brute(hand, groupSize):
    """The first card left (any card would do) must be in some group of groupSize consecutive
    numbers that contains it: try each of those groups, and recurse on the cards left over."""
    if len(hand) % groupSize:
        return False

    @cache
    def can_split(cards):
        if not cards:
            return True
        x = cards[0]
        for low in range(x - groupSize + 1, x + 1):
            rest = list(cards)
            for card in range(low, low + groupSize):
                if card not in rest:
                    break
                rest.remove(card)
            else:
                if can_split(tuple(rest)):
                    return True
        return False

    return can_split(tuple(sorted(hand)))


def naive(hand, groupSize):
    """The O(n²) simulation the large tests must reject, with built-ins doing the scans: find
    the smallest card left with min(), then remove its group card by card."""
    if len(hand) % groupSize:
        return False
    cards = list(hand)
    while cards:
        low = min(cards)
        for card in range(low, low + groupSize):
            if card not in cards:
                return False
            cards.remove(card)
    return True


def random_cases(rng: random.Random):
    for _ in range(300):
        size = rng.randint(1, 4)
        if rng.random() < 0.5:
            # Built from whole groups, so True unless a card gets changed below.
            hand = []
            for _ in range(rng.randint(1, 3)):
                low = rng.randint(0, 6)
                hand += range(low, low + size)
            if rng.random() < 0.3:
                hand[rng.randrange(len(hand))] = rng.randint(0, 9)
        else:
            hand = [rng.randint(0, 6) for _ in range(rng.randint(1, 10))]
        rng.shuffle(hand)
        yield (hand, size)
