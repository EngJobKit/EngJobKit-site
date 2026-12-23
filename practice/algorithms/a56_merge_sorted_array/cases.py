"""Tests for Merge Sorted Array. The method fills nums1 in place and returns nothing, so the test
reads nums1 afterwards ("check": "arg0" in problem.json).

No time limit: copying nums2 into the tail and calling sort() runs in C and is as fast as the
merge at any size these tests can hold, so the large inputs check correctness only."""

import random


def case(first: list[int], second: list[int]) -> tuple:
    """The arguments for two sorted lists: nums1 padded with a 0 for every value of nums2."""
    return (first + [0] * len(second), len(first), second, len(second))


def sorted_values(rng: random.Random, count: int, lo: int, hi: int) -> list[int]:
    return sorted(rng.randint(lo, hi) for _ in range(count))


SHOWN = [
    {"name": "Example 1", "args": ([2, 5, 8, 0, 0], 3, [3, 9], 2), "expect": [2, 3, 5, 8, 9]},
    {"name": "Example 2", "args": ([4, 0, 0, 0], 1, [1, 2, 6], 3), "expect": [1, 2, 4, 6]},
    {"name": "Example 3", "args": ([0], 0, [7], 1), "expect": [7]},
]

HIDDEN = [
    {"name": "nums2 is empty", "args": ([1, 2, 3], 3, [], 0), "expect": [1, 2, 3]},
    {"name": "nums1 has no values", "args": case([], [-2, 5, 5])},
    {"name": "nums2 all smaller", "args": case([10, 20, 30], [1, 2, 3])},
    {"name": "nums2 all larger", "args": case([1, 2], [3, 4])},
    {"name": "equal values on both sides", "args": case([5, 5], [5, 5])},
    {"name": "interleaved duplicates", "args": case([1, 3, 3, 5], [3, 3, 4])},
    {"name": "real zeros in nums1", "args": case([-3, 0], [0, 0, 1])},
    {"name": "negative values", "args": case([-9, -4], [-10, -4, 7])},
    {"name": "largest values", "args": case([-(10**9), 10**9], [0])},
    {"name": "one value each", "args": case([2], [1])},
    {
        "name": "5,000 values each",
        "args": case(
            sorted_values(random.Random(56), 5000, 0, 999),
            sorted_values(random.Random(560), 5000, 0, 999),
        ),
    },
    {
        "name": "8,000 values of nums2 before 2,000 of nums1",
        "args": case(list(range(5000, 7000)), sorted_values(random.Random(5600), 8000, 0, 4999)),
    },
]


def brute(nums1, m, nums2, n):
    return sorted(nums1[:m] + nums2)


def random_cases(rng: random.Random):
    for _ in range(200):
        yield case(
            sorted_values(rng, rng.randint(0, 6), -9, 9),
            sorted_values(rng, rng.randint(0, 6), -9, 9),
        )
