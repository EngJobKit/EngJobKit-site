"""Tests for Partition Equal Subset Sum. Expected outputs come from solution.py, checked against
brute()."""

import random

SHOWN = [
    {"name": "Example 1", "args": ([3, 1, 4, 2],), "expect": True},
    {"name": "Example 2", "args": ([2, 3, 9],), "expect": False},
    {"name": "Example 3", "args": ([1, 2, 4],), "expect": False},
]


def even_values(n: int, seed: int) -> list[int]:
    """n values from {2, 4, 6} whose total is 2 more than a multiple of 4: half the total is odd,
    and sums of even numbers are even, so no split exists. Every subset must be ruled out."""
    rng = random.Random(seed)
    values = [rng.choice([2, 4, 6]) for _ in range(n)]
    if sum(values) % 4 == 0:
        values[-1] = 4 if values[-1] != 4 else 2  # changes the total by 2 mod 4
    return values


def randoms(n: int, low: int, high: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(n)]


HIDDEN = [
    {"name": "one number", "args": ([5],), "expect": False},
    {"name": "two equal numbers", "args": ([7, 7],), "expect": True},
    {"name": "odd total", "args": ([1, 1, 1],), "expect": False},
    {"name": "one number bigger than half", "args": ([10, 1, 2, 3],), "expect": False},
    {"name": "even total, no split", "args": ([2, 2, 3, 5],), "expect": False},
    {"name": "balancing largest first fails", "args": ([3, 3, 2, 2, 2],), "expect": True},
    {"name": "six equal numbers", "args": ([4] * 6,), "expect": True},
    {"name": "five equal numbers", "args": ([4] * 5,), "expect": False},
    {"name": "200 ones", "args": ([1] * 200,), "expect": True},
    {"name": "200 hundreds", "args": ([100] * 200,), "expect": True},
    {"name": "largest total, no split", "args": ([100] * 199 + [2],), "expect": False},
    {
        "name": "200 random numbers",
        "args": (randoms(200, 1, 100, seed=252),),
    },
    # Trying subsets one by one is exponential: each of these leaves an astronomical number of
    # subsets to rule out. The DP has at most n x target = 80,000 states.
    {"name": "one 100 and 98 ones", "args": ([100] + [1] * 98,), "expect": False, "limit_ms": 500},
    {
        "name": "two 3s first, then 100 2s",
        "args": ([3, 3] + [2] * 100,),
        "expect": True,
        "limit_ms": 500,
    },
    {
        "name": "200 even numbers, half the total is odd",
        "args": (even_values(200, seed=252),),
        "expect": False,
        "limit_ms": 500,
    },
]


def brute(nums):
    """Build the set of every subset sum, then look for half the total."""
    total = sum(nums)
    sums = {0}
    for x in nums:
        sums |= {s + x for s in sums}
    return total % 2 == 0 and total // 2 in sums


def naive(nums):
    """Take or leave each number, recursively, without a memo: exponential. It already checks
    the parity and stops a branch once it overshoots, so it's the strongest plain version."""
    total = sum(nums)
    if total % 2:
        return False

    def go(i, left):
        if left == 0:
            return True
        if i == len(nums) or left < 0:
            return False
        return go(i + 1, left - nums[i]) or go(i + 1, left)

    return go(0, total // 2)


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 12)
        high = rng.choice([3, 10, 100])
        yield ([rng.randint(1, high) for _ in range(n)],)
