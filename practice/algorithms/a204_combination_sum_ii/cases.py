"""Tests for Combination Sum II. The answer is a list of combinations where neither order matters
("compare": "unordered_nested" in problem.json).

The time-limited tests defeat naive(), which searches the positions as if every element were
different and drops the repeats with a set: a hundred 1s with target 30 have one combination but
about 3 * 10**25 sets of positions that make it."""

import random


def spread(n: int, low: int, high: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(n)]


def shuffled(values: list[int], seed: int) -> list[int]:
    values = values[:]
    random.Random(seed).shuffle(values)
    return values


SHOWN = [
    {
        "name": "Example 1",
        "args": ([4, 1, 3, 2, 1, 5], 6),
        "expect": [[1, 1, 4], [1, 2, 3], [1, 5], [2, 4]],
    },
    {"name": "Example 2", "args": ([3, 3, 3, 3], 6), "expect": [[3, 3]]},
    {"name": "Example 3", "args": ([2, 5, 8], 4), "expect": []},
]

HIDDEN = [
    {"name": "one candidate, equal to the target", "args": ([9], 9), "expect": [[9]]},
    {"name": "one candidate, half the target", "args": ([4], 8), "expect": []},
    {"name": "target 1", "args": ([2, 1, 1, 3], 1), "expect": [[1]]},
    {"name": "every candidate too big", "args": ([31, 40, 50], 30), "expect": []},
    {
        "name": "every candidate together",
        "args": ([5, 1, 2, 4, 3], 15),
        "expect": [[1, 2, 3, 4, 5]],
    },
    {"name": "five copies of one value", "args": ([2, 2, 2, 2, 2], 6), "expect": [[2, 2, 2]]},
    {"name": "several runs of copies", "args": ([3, 1, 2, 3, 1, 2, 3, 1], 6)},
    {"name": "decreasing, with copies", "args": ([10, 8, 8, 6, 5, 5, 2, 1, 1], 16)},
    {"name": "the target among the candidates", "args": ([50, 30, 20, 10, 10], 30)},
    {"name": "thirty 1s, target 30", "args": ([1] * 30, 30), "expect": [[1] * 30]},
    {"name": "30 candidates from 1 to 10", "args": (spread(30, 1, 10, 204), 20)},
    {"name": "a hundred 1s, target 30", "args": ([1] * 100, 30), "limit_ms": 500},
    {
        "name": "20 copies of each value from 1 to 5, shuffled",
        "args": (shuffled([v for v in range(1, 6) for _ in range(20)], 205), 30),
        "limit_ms": 500,
    },
]


def brute(candidates, target):
    """Every combination of the elements so far (sorted tuples in a set, so each appears once),
    extended by one element at a time; each comprehension reads only the combinations made
    before that element, so no element is used twice."""
    combos = {()}
    for c in candidates:
        combos |= {tuple(sorted((*w, c))) for w in combos if sum(w) + c <= target}
    return [list(w) for w in combos if sum(w) == target]


def naive(candidates, target):
    """Search the positions as if every element were different, and keep one copy of each
    combination. Sorted and pruned, but every set of positions is still built."""
    candidates = sorted(candidates)
    found = set()
    path = []

    def build(start, remaining):
        if remaining == 0:
            found.add(tuple(path))
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            build(i + 1, remaining - candidates[i])
            path.pop()

    build(0, target)
    return [list(c) for c in found]


def random_cases(rng: random.Random):
    for _ in range(300):  # small values, so repeated values are common
        candidates = [rng.randint(1, 8) for _ in range(rng.randint(1, 10))]
        yield (candidates, rng.randint(1, 20))
