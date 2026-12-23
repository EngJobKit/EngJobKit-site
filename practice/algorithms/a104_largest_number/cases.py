"""Tests for Largest Number. Expected outputs come from solution.py, checked against brute().

No test has a time limit: the inputs are at most 100 numbers, and the approaches that fail here
are wrong (sorting by value, or by plain string order, or leaving leading zeros), not slow. The
hidden tests target those mistakes."""

import itertools
import random

SHOWN = [
    {"name": "Example 1", "args": ([5, 50, 56],), "expect": "56550"},
    {"name": "Example 2", "args": ([12, 121],), "expect": "12121"},
    {"name": "Example 3", "args": ([0, 0, 0],), "expect": "0"},
    {"name": "Example 4", "args": ([9, 87, 8, 0],), "expect": "98870"},
]

# Numbers whose digits are prefixes or repeats of each other's, where the order is hardest.
TRICKY = [0, 1, 2, 9, 10, 12, 21, 121, 212, 1212, 90, 909, 99, 100, 5, 50, 56, 8, 89, 83, 432,
          43243, 824, 8247, 1_000_000_000, 999_999_999]  # fmt: skip


def hundred(seed: int, tricky_share: float) -> list[int]:
    """100 numbers, some from TRICKY and the rest random with 1 to 10 digits."""
    rng = random.Random(seed)
    nums = []
    for _ in range(100):
        if rng.random() < tricky_share:
            nums.append(rng.choice(TRICKY))
        else:
            nums.append(rng.randint(0, 10 ** rng.randint(1, 9)))
    return nums


HIDDEN = [
    {"name": "a single zero", "args": ([0],), "expect": "0"},
    {"name": "a single number ending in 0", "args": ([10],), "expect": "10"},
    {"name": "the largest value", "args": ([1_000_000_000],), "expect": "1000000000"},
    {"name": "zeros and a one", "args": ([0, 0, 1],), "expect": "100"},
    {"name": "sorting by value fails", "args": ([9, 10],), "expect": "910"},
    {"name": "sorting as strings fails", "args": ([83, 8],), "expect": "883"},
    {"name": "a prefix that should go first", "args": ([4, 40, 45, 7],), "expect": "745440"},
    {"name": "the longer one goes first", "args": ([432, 43243],), "expect": "43243432"},
    {"name": "repeats of the same digits", "args": ([1, 11, 111],), "expect": "111111"},
    {"name": "every digit", "args": ([3, 0, 7, 1, 9, 4, 6, 2, 8, 5],), "expect": "9876543210"},
    {"name": "nines and near-nines", "args": ([999_999_998, 999_999_999, 9, 99],)},
    {"name": "824 and 8247", "args": ([824, 8247],), "expect": "8248247"},
    {"name": "100 numbers", "args": (hundred(104, 0.2),)},
    {"name": "100 numbers, mostly tricky", "args": (hundred(105, 0.8),)},
]


def brute(nums):
    """Every order for short lists. For long ones, a sort by a different key: each piece repeated
    and cut to 20 characters. Comparing those orders two pieces the same way as comparing a + b
    with b + a (both compare the endless repetitions aaa... and bbb...), which is what the
    explanation proves."""
    pieces = [str(x) for x in nums]
    if len(pieces) <= 7:
        best = max("".join(p) for p in itertools.permutations(pieces))
    else:
        best = "".join(sorted(pieces, key=lambda s: (s * 20)[:20], reverse=True))
    return best.lstrip("0") or "0"


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 6)
        yield (
            [
                rng.choice(TRICKY)
                if rng.random() < 0.6
                else rng.randint(0, 10 ** rng.randint(1, 9))
                for _ in range(n)
            ],
        )
