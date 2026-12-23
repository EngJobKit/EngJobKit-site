"""Tests for H-Index. Sorting (O(n log n)) and counting (O(n)) both pass; the time limits reject
trying each h and counting the qualifying papers with a full scan, which is O(n²)."""

import random


def small_answer(n: int, seed: int) -> list[int]:
    """Many papers with few citations: the h-index is at most 9, so trying h from n downwards
    scans the whole list about n times."""
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n)]


def middle_answer(n: int, seed: int) -> list[int]:
    """Citations spread evenly up to n: the h-index is near n / 2, so trying h upwards or
    downwards both scan the list about n / 2 times."""
    rng = random.Random(seed)
    return [rng.randint(0, n) for _ in range(n)]


SHOWN = [
    {"name": "Example 1", "args": ([4, 0, 6, 1, 5],), "expect": 3},
    {"name": "Example 2", "args": ([25, 8],), "expect": 2},
    {"name": "Example 3", "args": ([0, 0],), "expect": 0},
]

HIDDEN = [
    {"name": "one paper, never cited", "args": ([0],), "expect": 0},
    {"name": "one paper, cited", "args": ([7],), "expect": 1},
    {"name": "all equal", "args": ([2, 2, 2],), "expect": 2},
    {"name": "all equal to n", "args": ([3, 3, 3],), "expect": 3},
    {"name": "every count above n", "args": ([100, 200, 300],), "expect": 3},
    {"name": "ascending", "args": ([0, 1, 2, 3, 4, 5],), "expect": 3},
    {"name": "descending", "args": ([9, 7, 5, 3, 1],), "expect": 3},
    {"name": "all ones", "args": ([1, 1, 1, 1],), "expect": 1},
    {"name": "duplicates around the answer", "args": ([5, 5, 5, 5, 1, 1],), "expect": 4},
    {"name": "alternating", "args": ([1, 4, 1, 4, 1, 4],), "expect": 3},
    {"name": "largest counts", "args": ([10**9, 10**9, 0],), "expect": 2},
    {
        "name": "20,000 papers, h-index below 10",
        "args": (small_answer(20_000, seed=62),),
        "limit_ms": 500,
    },
    {
        "name": "15,000 papers, h-index near 7,500",
        "args": (middle_answer(15_000, seed=620),),
        "limit_ms": 500,
    },
]


def brute(citations):
    """The definition: the largest h with at least h papers cited at least h times."""
    return max(h for h in range(len(citations) + 1) if sum(c >= h for c in citations) >= h)


def naive(citations):
    """The O(n²) approach the time limits reject: try h from n downwards, counting the papers
    with at least h citations with a list comprehension each time."""
    for h in range(len(citations), -1, -1):
        if len([c for c in citations if c >= h]) >= h:
            return h


def random_cases(rng: random.Random):
    for _ in range(200):
        n = rng.randint(1, 10)
        top = rng.choice([3, 10, 30])
        yield ([rng.randint(0, top) for _ in range(n)],)
