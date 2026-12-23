"""Tests for Network Delay Time. Expected outputs come from solution.py, checked against brute()
(Bellman-Ford: relax every link until a pass changes nothing) on every case and on random ones.

The time-limited tests make Bellman-Ford take about one pass per server, O(V * E), against a few
milliseconds for Dijkstra. The first is a chain of 5,600 servers whose links are listed from the
far end, plus links pointing back up the chain, which never help but are read on every pass. The
second is a chain of 2,800 servers that the sender also reaches directly, each direct link a
little slower than the chain: every pass improves every server by one millisecond. That one also
defeats the queue-based variant of Bellman-Ford (SPFA), which re-processes the servers about
n / 2 times when the direct links are listed far end first."""

import random


def chain_far_first(n, extra, seed):
    """Servers in shuffled order along a chain from the sender; each link takes 1 to 9 ms and the
    links are listed from the far end. `extra` more links point back up the chain."""
    rng = random.Random(seed)
    labels = rng.sample(range(1, n + 1), n)
    times = [[labels[i - 1], labels[i], rng.randint(1, 9)] for i in range(n - 1, 0, -1)]
    used = {(u, v) for u, v, _ in times}
    while len(times) < n - 1 + extra:
        later, earlier = sorted(rng.sample(range(n), 2), reverse=True)
        u, v = labels[later], labels[earlier]
        if (u, v) not in used:
            used.add((u, v))
            times.append([u, v, rng.randint(1, 99)])
    return times, n, labels[0]


def ladder(m, seed):
    """The sender, then a chain of m servers with 1 ms links, listed from the far end. The sender
    also links straight to the i-th chain server (i = 1..m) in 2i ms, which is slower than the
    chain (i ms) except for the first one. Direct links are listed far end first too."""
    rng = random.Random(seed)
    labels = rng.sample(range(1, m + 2), m + 1)
    sender, chain = labels[0], labels[1:]
    times = [[chain[i - 1], chain[i], 1] for i in range(m - 1, 0, -1)]
    times += [[sender, chain[i], 2 * (i + 1) if i else 1] for i in range(m - 1, -1, -1)]
    return times, m + 1, sender


def random_network(rng, n, links, max_w):
    pairs = [(u, v) for u in range(1, n + 1) for v in range(1, n + 1) if u != v]
    chosen = rng.sample(pairs, min(links, len(pairs)))
    return [[u, v, rng.randint(0, max_w)] for u, v in chosen]


SHOWN = [
    {
        "name": "Example 1",
        "args": ([[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 1]], 4, 1),
        "expect": 4,
    },
    {"name": "Example 2", "args": ([[2, 1, 3], [2, 3, 5]], 3, 2), "expect": 5},
    {"name": "Example 3", "args": ([[1, 2, 1], [3, 2, 1]], 3, 1), "expect": -1},
]

HIDDEN = [
    {"name": "one server, no links", "args": ([], 1, 1), "expect": 0},
    {
        "name": "two servers, the link points the wrong way",
        "args": ([[2, 1, 5]], 2, 1),
        "expect": -1,
    },
    {"name": "two servers", "args": ([[1, 2, 7]], 2, 1), "expect": 7},
    {
        "name": "zero-time links",
        "args": ([[3, 1, 0], [1, 2, 0], [2, 4, 0]], 4, 3),
        "expect": 0,
    },
    {
        "name": "a longer detour beats the direct link",
        "args": ([[1, 5, 50], [1, 2, 10], [2, 3, 10], [3, 4, 10], [4, 5, 10]], 5, 1),
        "expect": 40,
    },
    {
        "name": "the sender is the last server",
        "args": ([[4, 1, 2], [4, 2, 9], [1, 3, 3], [3, 2, 1]], 4, 4),
        "expect": 6,
    },
    {
        "name": "links lead back to the sender",
        "args": ([[1, 2, 1], [2, 1, 1], [2, 3, 2], [3, 1, 1]], 3, 1),
        "expect": 3,
    },
    {
        "name": "one server only sends",
        "args": ([[1, 2, 1], [2, 3, 1], [4, 3, 1]], 4, 1),
        "expect": -1,
    },
    {
        "name": "a star out of the sender",
        "args": ([[2, v, v * 3] for v in (1, 3, 4, 5, 6)], 6, 2),
        "expect": 18,
    },
    {
        "name": "40 servers, random links",
        "args": (random_network(random.Random(1), 40, 200, 30), 40, 7),
    },
    {
        "name": "300 servers, sparse random links",
        "args": (random_network(random.Random(2), 300, 900, 99), 300, 1),
    },
    {
        "name": "5,600 servers in a chain listed from the far end",
        "args": chain_far_first(5600, 600, 3),
        "limit_ms": 500,
    },
    {
        "name": "a chain of 2,800 servers, each also linked directly but slower",
        "args": ladder(2800, 4),
        "expect": 2800,
        "limit_ms": 250,
    },
]


def brute(times, n, k):
    """Bellman-Ford: relax every link until a full pass changes nothing (at most n - 1 passes)."""
    inf = float("inf")
    dist = [inf] * (n + 1)
    dist[k] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in times:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    latest = max(dist[1:])
    return -1 if latest == inf else latest


def random_cases(rng: random.Random):
    for _ in range(300):
        n = rng.randint(1, 8)
        links = rng.randint(0, n * (n - 1))
        yield (random_network(rng, n, links, rng.choice((0, 3, 9))), n, rng.randint(1, n))
