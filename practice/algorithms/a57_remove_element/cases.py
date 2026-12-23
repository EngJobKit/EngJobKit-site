"""Tests for Remove Element. The method compacts nums in place, so the test reads nums afterwards
("check": "arg0" in problem.json). Only its first k elements count, in any order, so checker.py
recomputes k from the arguments and checks them."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([4, 1, 4, 2, 4], 4), "expect": [1, 2, 4, 2, 4]},
    {
        "name": "Example 2",
        "args": ([0, 3, 3, 7, 1, 3, 9], 3),
        "expect": [0, 7, 1, 9, 1, 3, 9],
    },
    {"name": "Example 3", "args": ([5, 6], 8), "expect": [5, 6]},
]


def back_half(n: int, val: int, seed: int) -> list[int]:
    """Random digits other than val, then val in every slot of the back half. Calling
    nums.remove(val) until it fails scans past the front half and shifts the back half on every
    call: n²/4 steps."""
    rng = random.Random(seed)
    front = [rng.choice([d for d in range(10) if d != val]) for _ in range(n // 2)]
    return front + [val] * (n - n // 2)


HIDDEN = [
    {"name": "empty array", "args": ([], 1)},
    {"name": "one element, removed", "args": ([3], 3)},
    {"name": "one element, kept", "args": ([3], 4)},
    {"name": "every element removed", "args": ([2, 2, 2, 2], 2)},
    {"name": "nothing removed", "args": ([1, 2, 3, 4], 5)},
    {"name": "val at both ends", "args": ([7, 1, 2, 7], 7)},
    {"name": "runs of val", "args": ([1, 1, 2, 2, 1, 1, 3], 1)},
    {"name": "val is zero", "args": ([0, 0, 5, 0], 0)},
    {"name": "val fills the front", "args": ([9, 9, 9, 1, 2], 9)},
    {"name": "largest values", "args": ([100, 0, 100, 50], 100)},
    {"name": "duplicates kept", "args": ([6, 4, 6, 4, 4], 6)},
    {
        "name": "40,000 digits, nothing removed",
        "args": ([rng.randint(0, 8) for rng in [random.Random(57)] for _ in range(40_000)], 9),
    },
    {
        "name": "40,000 digits, val fills the back half",
        "args": (back_half(40_000, 9, seed=570), 9),
        "limit_ms": 500,
    },
]


def brute(nums, val):
    """One valid answer: the kept values in order, then copies of val."""
    kept = [x for x in nums if x != val]
    return kept + [val] * (len(nums) - len(kept))


def naive(nums, val):
    """The O(n²) shortcut the large test must reject: remove() each copy of val. Each call
    scans from the front and shifts everything after the removed element."""
    while val in nums:
        nums.remove(val)
    return len(nums)


def random_cases(rng: random.Random):
    for _ in range(200):
        nums = [rng.randint(0, 4) for _ in range(rng.randint(0, 9))]
        yield (nums, rng.randint(0, 5))
