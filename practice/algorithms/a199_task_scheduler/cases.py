"""Tests for Task Scheduler. Expected outputs come from solution.py, checked against brute()
(a unit-by-unit simulation; the greedy it uses was also checked against an exhaustive search of
every schedule on small inputs).

The cooldown n goes up to 10^4 here (LeetCode stops at 100), so the answer can reach 10^8 time
units: the large tests reject any solution that steps through idle time one unit at a time."""

import random

SHOWN = [
    {"name": "Example 1", "args": (["X", "X", "X", "Y", "Y", "Z"], 2), "expect": 7},
    {"name": "Example 2", "args": (["A", "B", "A", "B", "C", "C"], 1), "expect": 6},
    {"name": "Example 3", "args": (["Q", "Q", "Q", "Q"], 3), "expect": 13},
]

LETTERS = [chr(ord("A") + i) for i in range(26)]


def one_dominant(dominant: int, others: int, seed: int) -> list[str]:
    """`dominant` A tasks and `others` tasks spread over the other 25 labels, shuffled."""
    tasks = ["A"] * dominant + [LETTERS[1 + i % 25] for i in range(others)]
    random.Random(seed).shuffle(tasks)
    return tasks


def random_tasks(count: int, labels: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return [rng.choice(LETTERS[:labels]) for _ in range(count)]


HIDDEN = [
    {"name": "no cooldown", "args": (["M", "N", "M"], 0), "expect": 3},
    {"name": "one task", "args": (["K"], 5), "expect": 1},
    {"name": "one label, n = 1", "args": (["A", "A", "A"], 1), "expect": 5},
    {"name": "no idle needed", "args": (["A", "B", "C", "A", "B", "C"], 2), "expect": 6},
    {"name": "alphabetical order fails", "args": (["A", "B", "B", "B"], 1), "expect": 5},
    {"name": "rarest first fails", "args": (["A", "A", "A", "B", "C"], 2), "expect": 7},
    {
        "name": "several labels share the top count",
        "args": (["A", "A", "B", "B", "C", "C", "D"], 2),
        "expect": 7,
    },
    {"name": "cooldown longer than the labels", "args": (["A", "A", "B", "B"], 10), "expect": 13},
    {"name": "two tasks, huge cooldown", "args": (["Z", "Z"], 10_000), "expect": 10_002},
    {"name": "all 26 labels twice", "args": (LETTERS * 2, 25), "expect": 52},
    {"name": "one label dominates", "args": (one_dominant(10, 25, 3), 3), "expect": 37},
    {"name": "300 random tasks", "args": (random_tasks(300, 6, 4), 7)},
    {
        "name": "10,000 tasks of one label, n = 10,000",
        "args": (["A"] * 10_000, 10_000),
        "limit_ms": 500,
    },
    {
        "name": "10,000 tasks, one label has half",
        "args": (one_dominant(5_000, 5_000, 5), 10_000),
        "limit_ms": 500,
    },
]


def brute(tasks, n):
    """Simulate every time unit, running the ready label with the most tasks left."""
    left = {}
    for task in tasks:
        left[task] = left.get(task, 0) + 1
    next_ok = dict.fromkeys(left, 0)
    time = done = 0
    while done < len(tasks):
        ready = [t for t in left if left[t] and next_ok[t] <= time]
        if ready:
            pick = max(ready, key=lambda t: left[t])
            left[pick] -= 1
            next_ok[pick] = time + n + 1
            done += 1
        time += 1
    return time


def naive(tasks, n):
    """The heap simulation without the jump: one loop iteration per time unit, idle units
    included, so O(answer), which is up to about 10^8 here. The large tests must reject it."""
    import heapq
    from collections import Counter, deque

    ready = [-c for c in Counter(tasks).values()]
    heapq.heapify(ready)
    cooling = deque()
    time = 0
    while ready or cooling:
        while cooling and cooling[0][0] <= time:
            heapq.heappush(ready, cooling.popleft()[1])
        if ready:
            left = heapq.heappop(ready) + 1
            if left < 0:
                cooling.append((time + n + 1, left))
        time += 1
    return time


def random_cases(rng: random.Random):
    for _ in range(300):
        labels = rng.randint(1, 5)
        tasks = [rng.choice(LETTERS[:labels]) for _ in range(rng.randint(1, 10))]
        yield (tasks, rng.randint(0, 4))
