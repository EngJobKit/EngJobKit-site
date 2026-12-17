"""Unsupervised methods: k-means, a Gaussian mixture fitted with EM, DBSCAN, Otsu's threshold
and voxel downsampling."""

from __future__ import annotations

from collections import defaultdict
from itertools import product

import numpy as np


def kmeans(x: np.ndarray, k: int, rng, iterations: int = 100):
    """Lloyd's algorithm with k-means++ seeding. Returns (centres, labels).

    It alternates "give each point to its closest centre" and "move each centre to the mean of
    its points". It assumes round clusters of similar size, and k must be chosen."""
    centres = x[[rng.integers(len(x))]]
    while len(centres) < k:  # k-means++: prefer a next centre far from the ones we have
        d2 = ((x[:, None] - centres[None]) ** 2).sum(2).min(1)
        centres = np.vstack([centres, x[rng.choice(len(x), p=d2 / d2.sum())]])
    for _ in range(iterations):
        labels = ((x[:, None] - centres[None]) ** 2).sum(2).argmin(1)
        moved = np.array(
            [x[labels == j].mean(0) if (labels == j).any() else centres[j] for j in range(k)]
        )
        if np.allclose(moved, centres):
            break
        centres = moved
    return centres, labels


def log_gaussian(x: np.ndarray, mean: np.ndarray, cov: np.ndarray) -> np.ndarray:
    """log N(x | mean, cov) per row, through a Cholesky factor, which is stable."""
    chol = np.linalg.cholesky(cov)
    z = np.linalg.solve(chol, (x - mean).T)
    return -0.5 * (z**2).sum(0) - np.log(np.diag(chol)).sum() - 0.5 * x.shape[1] * np.log(2 * np.pi)


def gmm(x: np.ndarray, k: int, rng, iterations: int = 100, tol: float = 1e-6):
    """A Gaussian mixture by expectation-maximization. Returns (weights, means, covariances,
    responsibilities).

    E step: how likely each component made each point. M step: refit each component to the
    points, weighted by that likelihood. The log likelihood never goes down, but it can stop at
    a local maximum, so the start matters. Soft k-means, with shapes and sizes."""
    n, dim = x.shape
    _, labels = kmeans(x, k, rng)
    resp = np.eye(k)[labels]
    previous = -np.inf
    for _ in range(iterations):
        # M step. The added diagonal stops a component collapsing onto one point, where the
        # likelihood is infinite.
        size = resp.sum(0) + 1e-12
        weights = size / n
        means = resp.T @ x / size[:, None]
        covs = np.array(
            [
                (resp[:, j, None] * (x - means[j])).T @ (x - means[j]) / size[j]
                + 1e-6 * np.eye(dim)
                for j in range(k)
            ]
        )
        # E step, in log space so tiny densities don't become zero.
        logs = np.stack(
            [np.log(weights[j]) + log_gaussian(x, means[j], covs[j]) for j in range(k)], axis=1
        )
        total = np.logaddexp.reduce(logs, axis=1)
        resp = np.exp(logs - total[:, None])
        if total.mean() - previous < tol:
            break
        previous = total.mean()
    return weights, means, covs, resp


def dbscan(x: np.ndarray, eps: float, min_points: int) -> np.ndarray:
    """Density-based clustering: a point with min_points neighbours within eps is a core point;
    clusters grow from core to core. Returns a label per point, -1 for noise.

    No k, any shape, and outliers stay outliers. Its weakness is one eps for all densities,
    which a LiDAR cloud (dense near, sparse far) violates. A grid with cells of side eps means
    each point only checks the cells around it."""
    cells = defaultdict(list)
    keys = np.floor(x / eps).astype(int)
    for i, key in enumerate(map(tuple, keys)):
        cells[key].append(i)
    around = list(product((-1, 0, 1), repeat=x.shape[1]))
    neighbours: list[np.ndarray] = [None] * len(x)
    for key, members in cells.items():
        candidates = np.array(
            [
                i
                for off in around
                for i in cells.get(tuple(map(sum, zip(key, off, strict=True))), ())
            ]
        )
        close = ((x[members, None] - x[None, candidates]) ** 2).sum(2) <= eps**2
        for i, row in zip(members, close, strict=True):
            neighbours[i] = candidates[row]
    core = np.array([len(n) >= min_points for n in neighbours])
    labels = np.full(len(x), -1)
    cluster = 0
    for start in np.flatnonzero(core):
        if labels[start] != -1:
            continue
        labels[start] = cluster
        stack = [start]
        while stack:
            for j in neighbours[stack.pop()]:
                if labels[j] == -1:
                    labels[j] = cluster
                    if core[j]:  # border points join but don't spread the cluster
                        stack.append(j)
        cluster += 1
    return labels


def otsu(values: np.ndarray, bins: int = 256) -> float:
    """The threshold that best splits a histogram in two, by maximizing the variance between the
    two groups, w0 w1 (mu0 - mu1)^2 (which also minimizes the variance within them)."""
    count, edges = np.histogram(values, bins=bins)
    mids = (edges[:-1] + edges[1:]) / 2
    w0 = np.cumsum(count)[:-1]
    w1 = count.sum() - w0
    s0 = np.cumsum(count * mids)[:-1]
    s1 = (count * mids).sum() - s0
    with np.errstate(invalid="ignore", divide="ignore"):
        between = w0 * w1 * (s0 / w0 - s1 / w1) ** 2
    between = np.nan_to_num(between)
    best = np.flatnonzero(between >= between.max() * (1 - 1e-12))  # an empty gap ties
    return float(edges[1:-1][best].mean())


def voxel_downsample(points: np.ndarray, size: float, dims: int | None = None):
    """One point per occupied cell of side `size`, at the mean of the cell's points, and how
    many there were. It evens out density and shrinks the data. Only the first `dims` columns
    choose the cell; the rest (brightness, say) are just averaged."""
    keys = np.floor(points[:, :dims] / size).astype(np.int64)
    _, inverse, count = np.unique(keys, axis=0, return_inverse=True, return_counts=True)
    total = np.zeros((len(count), points.shape[1]))
    np.add.at(total, inverse.ravel(), points)
    return total / count[:, None], count
