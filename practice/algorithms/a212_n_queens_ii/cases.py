"""Tests for N-Queens II.

n only goes up to 10, so every value of n is tested. The time-limited test defeats brute(), which
counts the column permutations with no shared diagonal: 10! = 3.6 million permutations take about
two seconds in Python, while the pruned search visits 35,539 partial placements. At n = 9 the
permutations take about 0.2 s, too close to any fair limit, so that test checks the answer only."""

from itertools import combinations, permutations

SHOWN = [
    {"name": "Example 1", "args": (5,), "expect": 10},
    {"name": "Example 2", "args": (6,), "expect": 4},
    {"name": "Example 3", "args": (2,), "expect": 0},
]

HIDDEN = [
    {"name": "one square", "args": (1,), "expect": 1},
    {"name": "3 x 3 has no placement", "args": (3,), "expect": 0},
    {"name": "4 x 4", "args": (4,), "expect": 2},
    {"name": "7 x 7", "args": (7,), "expect": 40},
    {"name": "8 x 8", "args": (8,), "expect": 92},
    {"name": "9 x 9", "args": (9,), "expect": 352},
    {"name": "10 x 10", "args": (10,), "expect": 724, "limit_ms": 500},
]


def brute(n):
    """One queen per row and per column means the columns are a permutation of range(n); count
    the permutations where no two queens share a diagonal."""
    return sum(
        all(abs(cols[a] - cols[b]) != b - a for a, b in combinations(range(n), 2))
        for cols in permutations(range(n))
    )


def random_cases(rng):
    """There are only ten inputs; check the small ones against brute() again."""
    for n in range(1, 9):
        yield (n,)
