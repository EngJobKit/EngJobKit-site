"""Tests for Merge Triplets to Form Target Triplet. Expected outputs come from solution.py,
checked against brute(), which builds every triplet that merging can ever produce. That set can
grow huge, so brute() is also the slow approach the time-limited tests must reject."""

import random

SHOWN = [
    {
        "name": "Example 1",
        "args": ([[1, 4, 2], [3, 1, 2], [2, 2, 6], [3, 2, 1]], [3, 4, 2]),
        "expect": True,
    },
    {"name": "Example 2", "args": ([[2, 5, 1], [4, 1, 3]], [4, 5, 2]), "expect": False},
    {
        "name": "Example 3",
        "args": ([[6, 1, 1], [1, 6, 1], [1, 1, 6], [7, 6, 6]], [6, 6, 6]),
        "expect": True,
    },
]


def decoys(n: int, target: list[int], seed: int) -> list[list[int]]:
    """n random triplets that never match a target value exactly: about half of them fit under
    the target, and merging those makes a great many different triplets."""
    rng = random.Random(seed)
    out = []
    while len(out) < n:
        t = [rng.randint(1, 1000) for _ in range(3)]
        if all(v != goal for v, goal in zip(t, target, strict=True)):
            out.append(t)
    return out


TARGET = [700, 800, 900]
# Three safe triplets, each supplying one target value: True, but only with all three.
REACHABLE = [*decoys(4_500, TARGET, 278), [700, 5, 5], [5, 800, 5], [5, 5, 900]]
# The only triplet with the third target value is too big in front: False.
UNREACHABLE = [*decoys(4_500, TARGET, 279), [700, 5, 5], [5, 800, 5], [701, 5, 900]]

HIDDEN = [
    {"name": "the target is already there", "args": ([[1, 2, 3]], [1, 2, 3]), "expect": True},
    {"name": "one triplet, not the target", "args": ([[1, 2, 3]], [1, 2, 4]), "expect": False},
    {
        "name": "duplicates of the target",
        "args": ([[2, 3, 4], [2, 3, 4]], [2, 3, 4]),
        "expect": True,
    },
    {
        "name": "each triplet supplies one value",
        "args": ([[2, 1, 1], [1, 3, 1], [1, 1, 4]], [2, 3, 4]),
        "expect": True,
    },
    {
        "name": "every triplet is too big somewhere",
        "args": ([[5, 1, 1], [1, 5, 1], [1, 1, 5]], [4, 4, 4]),
        "expect": False,
    },
    {
        "name": "every triplet is too small everywhere",
        "args": ([[1, 1, 1], [2, 2, 2]], [3, 3, 3]),
        "expect": False,
    },
    {
        "name": "the right first value comes with a value too big",
        "args": ([[3, 5, 1], [1, 4, 2]], [3, 4, 2]),
        "expect": False,
    },
    {
        "name": "a missing value hides in an unusable triplet",
        "args": ([[4, 4, 1], [1, 2, 9]], [4, 4, 2]),
        "expect": False,
    },
    {
        "name": "safe triplets that match nothing don't hurt",
        "args": ([[1, 1, 1], [2, 2, 2], [3, 1, 1], [1, 3, 3]], [3, 3, 3]),
        "expect": True,
    },
    {
        "name": "the largest values",
        "args": ([[1000, 1, 1], [1, 1000, 1000]], [1000, 1000, 1000]),
        "expect": True,
    },
    {
        "name": "4,503 triplets, the last three needed",
        "args": (REACHABLE, TARGET),
        "expect": True,
        "limit_ms": 500,
    },
    {
        "name": "4,503 triplets, one value out of reach",
        "args": (UNREACHABLE, TARGET),
        "expect": False,
        "limit_ms": 500,
    },
]


def brute(triplets, target):
    """Every triplet that merging can produce is the position-by-position maximum of some
    non-empty group of the original triplets (merge them one by one into the same slot), and
    every such maximum can be produced. Build them all and look for the target."""
    reachable = set()
    for t in triplets:
        t = tuple(t)
        reachable |= {tuple(max(p, q) for p, q in zip(r, t, strict=True)) for r in reachable}
        reachable.add(t)
    return tuple(target) in reachable


def random_cases(rng: random.Random):
    for _ in range(300):
        triplets = [[rng.randint(1, 4) for _ in range(3)] for _ in range(rng.randint(1, 6))]
        if rng.random() < 0.5:
            # The merge of a random group, so often True; sometimes nudge one value.
            group = rng.sample(triplets, rng.randint(1, len(triplets)))
            target = [max(t[k] for t in group) for k in range(3)]
            if rng.random() < 0.3:
                target[rng.randrange(3)] = rng.randint(1, 4)
        else:
            target = [rng.randint(1, 4) for _ in range(3)]
        yield (triplets, target)
