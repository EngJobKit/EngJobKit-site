"""The classical answer to "where are the lane lines in this scene": no learning, just the
tools from the earlier sections chained together. It is the baseline a learned model has to beat
and, in the real world, the fallback it has to be compared with.

    paint points -> DBSCAN -> robust polynomial per cluster -> a line with a score
"""

from __future__ import annotations

import numpy as np

from .cluster import dbscan
from .robust import huber_fit, ransac
from .scenes import LINE_X, Scene


def paint_points(points: np.ndarray, sigmas: float = 4.5) -> np.ndarray:
    """The bright returns. The brightness of paint depends on the scene (a gain of 0.6 to 1.4),
    so no fixed number works; instead take everything `sigmas` robust standard deviations above
    the median, and the median and MAD (median absolute deviation) are almost unmoved by the
    1% of points that are paint."""
    brightness = points[:, 2]
    median = np.median(brightness)
    spread = 1.4826 * np.median(np.abs(brightness - median))
    return points[brightness > median + sigmas * spread, :2]


def vander(x: np.ndarray, degree: int) -> np.ndarray:
    return np.vander(x / 20.0, degree + 1, increasing=True)


def fit_line(cluster: np.ndarray, rng, degree: int = 3):
    """y(x) as a polynomial: RANSAC to find the points that agree, then a Huber fit on them."""
    if len(cluster) <= degree + 1:
        return None
    a, b = vander(cluster[:, 0], degree), cluster[:, 1]
    _, inliers = ransac(a, b, 0.25, rng, iterations=40)
    if inliers.sum() <= degree + 1:
        return None
    coefficients = huber_fit(a[inliers], b[inliers], delta=0.1)
    return coefficients, inliers


def find_lines(scene: Scene, rng, min_points: int = 8):
    """(lines (n, 10, 2), scores (n,), dashed (n,)): one polynomial per cluster of paint.

    The score is how much of the 48 m the cluster covers times the share of its points that fit,
    so a short clump of glints ranks below a long line."""
    paint = paint_points(scene.points)
    if len(paint) < min_points:
        return np.zeros((0, len(LINE_X), 2)), np.zeros(0), np.zeros(0, dtype=bool)
    labels = dbscan(paint / [20.0, 1.0], eps=0.8, min_points=min_points)
    lines, scores, dashed = [], [], []
    for label in range(labels.max() + 1):
        cluster = paint[labels == label]
        fit = fit_line(cluster, rng)
        if fit is None:
            continue
        coefficients, inliers = fit
        lo, hi = cluster[:, 0].min(), cluster[:, 0].max()
        # A line is evaluated at every station, even past the data: that extrapolation is
        # exactly where the classical fit is weakest.
        lines.append(np.column_stack([LINE_X, vander(LINE_X, 3) @ coefficients]))
        scores.append(min(1.0, (hi - lo) / 40.0) * inliers.mean())
        occupied = np.unique(((cluster[:, 0] - lo) // 1.0).astype(int))
        dashed.append(len(occupied) < 0.75 * max(hi - lo, 1.0))
    if not lines:
        return np.zeros((0, len(LINE_X), 2)), np.zeros(0), np.zeros(0, dtype=bool)
    return np.stack(lines), np.array(scores), np.array(dashed)
