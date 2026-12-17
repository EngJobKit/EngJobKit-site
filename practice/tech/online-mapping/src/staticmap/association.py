"""Which detection is which: optimal assignment with gating, and the Viterbi algorithm for
sequences."""

from __future__ import annotations

import numpy as np


def hungarian(cost: np.ndarray) -> list[tuple[int, int]]:
    """The assignment of rows to columns with the least total cost, each used at most once.
    Returns (row, column) pairs, min(rows, columns) of them. O(n^2 m).

    It grows one assignment at a time along the cheapest augmenting path, keeping a potential
    per row and column (the dual variables) so that all reduced costs stay non-negative."""
    cost = np.asarray(cost, dtype=float)
    if cost.shape[0] > cost.shape[1]:
        return sorted((r, c) for c, r in hungarian(cost.T))
    n, m = cost.shape
    u, v = np.zeros(n + 1), np.zeros(m + 1)
    owner = np.zeros(m + 1, dtype=int)  # the row (from 1) holding each column; 0 = free
    way = np.zeros(m + 1, dtype=int)
    for row in range(1, n + 1):
        owner[0], column = row, 0
        best = np.full(m + 1, np.inf)
        used = np.zeros(m + 1, dtype=bool)
        while owner[column]:
            used[column] = True
            current = owner[column]
            free = np.flatnonzero(~used)
            reduced = cost[current - 1, free - 1] - u[current] - v[free]
            better = reduced < best[free]
            best[free[better]], way[free[better]] = reduced[better], column
            following = free[best[free].argmin()]
            delta = best[following]
            u[owner[used]] += delta
            v[used] -= delta
            best[~used] -= delta
            column = following
        while column:  # flip the path
            owner[column] = owner[way[column]]
            column = way[column]
    return sorted((int(owner[j]) - 1, j - 1) for j in range(1, m + 1) if owner[j])


def match(cost: np.ndarray, gate: float) -> list[tuple[int, int]]:
    """Optimal assignment where a pair costing more than `gate` is never made: a detection may
    stay unmatched (something new), and so may a map entry (something gone)."""
    if cost.size == 0:
        return []
    gated = np.where(cost <= gate, cost, gate * 1000)
    return [(r, c) for r, c in hungarian(gated) if cost[r, c] <= gate]


def viterbi(log_emission: np.ndarray, log_transition: np.ndarray) -> np.ndarray:
    """The most likely hidden state sequence of a hidden Markov model: dynamic programming over
    (time, state), O(T k^2). log_emission is (T, k); log_transition[i, j] is from i to j."""
    steps, k = log_emission.shape
    score = log_emission[0].copy()
    back = np.zeros((steps, k), dtype=int)
    for t in range(1, steps):
        through = score[:, None] + log_transition
        back[t] = through.argmax(0)
        score = through.max(0) + log_emission[t]
    path = np.empty(steps, dtype=int)
    path[-1] = score.argmax()
    for t in range(steps - 1, 0, -1):
        path[t - 1] = back[t, path[t]]
    return path
