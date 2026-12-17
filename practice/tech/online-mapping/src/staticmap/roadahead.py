"""Completing the road: given the lane lines the sensors saw out to 24 m, what is there from 28 m
to 48 m? The right answer is not one road but a distribution of them, because the curve may or
may not start just beyond what was seen.

This file has the task, the classical forecasters (a polynomial and a Gaussian process, which
give a mean and an uncertainty) and the scoring. The generative models are in deep/generative.py.
"""

from __future__ import annotations

import numpy as np

from . import scenes
from .metrics import gaussian_crps, interval_coverage, sample_crps
from .robust import gp_predict, least_squares

SEEN, AHEAD = slice(0, 6), slice(6, 12)  # x = 4..24 m, and 28..48 m
X_SEEN, X_AHEAD = scenes.LAYOUT_X[SEEN], scenes.LAYOUT_X[AHEAD]


def dataset(n: int, seed: int, sharpness: float = 1.0) -> np.ndarray:
    """(n, 4, 12): the four lines of random three-lane roads at x = 4 ... 48 m."""
    rng = np.random.default_rng(seed)
    return np.stack([scenes.layout(rng, sharpness) for _ in range(n)])


def polynomial(seen: np.ndarray, degree: int = 2, ridge: float = 1e-3) -> np.ndarray:
    """Extrapolate each line with a polynomial fitted to the part that was seen.

    A polynomial is a fine interpolator and a dangerous extrapolator: a small error in the
    highest coefficient is multiplied by x^degree, and x doubles between the data and the end."""
    a_seen = np.vander(X_SEEN / 20, degree + 1, increasing=True)
    a_ahead = np.vander(X_AHEAD / 20, degree + 1, increasing=True)
    out = np.empty(seen.shape[:2] + (len(X_AHEAD),))
    for i in range(seen.shape[0]):
        for j in range(seen.shape[1]):
            out[i, j] = a_ahead @ least_squares(a_seen, seen[i, j], ridge=ridge)
    return out


def gaussian_process(seen: np.ndarray, length: float, signal: float, noise: float = 0.05):
    """(mean, std) of the lines ahead: a straight line through the seen part, plus a Gaussian
    process on what is left. Without the line a GP drifts back to its mean beyond the data."""
    a = np.vander(X_SEEN / 20, 2, increasing=True)
    a_ahead = np.vander(X_AHEAD / 20, 2, increasing=True)
    mean = np.empty(seen.shape[:2] + (len(X_AHEAD),))
    std = np.empty_like(mean)
    for i in range(seen.shape[0]):
        for j in range(seen.shape[1]):
            trend = least_squares(a, seen[i, j])
            m, s = gp_predict(X_SEEN, seen[i, j] - a @ trend, X_AHEAD, length, signal, noise)
            mean[i, j], std[i, j] = a_ahead @ trend + m, s
    return mean, std


def score_gaussian(mean, std, truth) -> dict[str, float]:
    z = 1.6449  # a 90% interval
    return {
        "rmse": float(np.sqrt(np.mean((mean - truth) ** 2))),
        "crps": float(gaussian_crps(mean, std, truth).mean()),
        "coverage": interval_coverage(mean - z * std, mean + z * std, truth),
        "width": float(2 * z * std.mean()),
    }


def score_samples(samples: np.ndarray, truth: np.ndarray) -> dict[str, float]:
    """`samples` is (n, S, 4, 6): S draws for each of n scenes."""
    n, count = samples.shape[:2]
    flat = samples.reshape(n, count, -1).transpose(0, 2, 1).reshape(-1, count)
    # The "weibull" quantile rule puts the ends at p (S + 1), so that an interval from S draws
    # holds 90% of the next draw on average; the default rule undercovers by 5 points at S = 32.
    low, high = np.quantile(flat, [0.05, 0.95], axis=1, method="weibull")
    target = truth.reshape(-1)
    return {
        "rmse": float(np.sqrt(np.mean((flat.mean(1) - target) ** 2))),
        "crps": float(sample_crps(flat, target).mean()),
        "coverage": interval_coverage(low, high, target),
        "width": float((high - low).mean()),
    }


def tune_gaussian_process(seen, truth) -> tuple[float, float]:
    """The (length, signal) with the best CRPS on a validation set. Hyperparameters picked on
    the data they are scored on would flatter the method, so use a separate set."""
    best, best_crps = (20.0, 1.0), np.inf
    for length in (10.0, 20.0, 40.0):
        for signal in (0.2, 0.5, 1.0, 2.0):
            mean, std = gaussian_process(seen, length, signal)
            crps = gaussian_crps(mean, std, truth).mean()
            if crps < best_crps:
                best, best_crps = (length, signal), crps
    return best
