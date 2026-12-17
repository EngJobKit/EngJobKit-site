"""Fitting models to data that has outliers: least squares and its weaknesses, RANSAC, robust
losses, the Hough transform, and Gaussian process regression."""

from __future__ import annotations

import numpy as np


def least_squares(a: np.ndarray, b: np.ndarray, weights=None, ridge: float = 0.0):
    """Minimize sum w_i (a_i x - b_i)^2 + ridge |x|^2.

    lstsq (an SVD inside) is stable; forming and inverting a^T a squares the condition number.
    Ridge is the same as appending sqrt(ridge) * I rows with a target of zero."""
    if weights is not None:
        root = np.sqrt(weights)
        a, b = a * root[:, None], b * root
    if ridge:
        a = np.vstack([a, np.sqrt(ridge) * np.eye(a.shape[1])])
        b = np.concatenate([b, np.zeros(a.shape[1])])
    return np.linalg.lstsq(a, b, rcond=None)[0]


def total_least_squares_line(points: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The line minimizing perpendicular distances: (a point on it, its unit direction).

    Ordinary least squares y = mx + c assumes x is exact and breaks on vertical lines. When both
    coordinates are noisy, as with sensor points, take the first principal component."""
    centre = points.mean(0)
    return centre, np.linalg.svd(points - centre)[2][0]


def huber_weights(residual: np.ndarray, delta: float) -> np.ndarray:
    """IRLS weights of the Huber loss: quadratic near zero, linear beyond delta, so a point's
    pull stops growing with its distance."""
    return np.minimum(1.0, delta / np.maximum(np.abs(residual), 1e-12))


def huber_fit(a, b, delta: float, iterations: int = 15) -> np.ndarray:
    """Iteratively reweighted least squares: solve, reweight by the residuals, solve again."""
    x = least_squares(a, b)
    for _ in range(iterations):
        x = least_squares(a, b, weights=huber_weights(a @ x - b, delta))
    return x


def ransac_iterations(inlier_ratio: float, sample_size: int, confidence: float = 0.99) -> int:
    """How many random samples make it `confidence` likely that at least one is all inliers:
    N = log(1 - p) / log(1 - w^s)."""
    all_inliers = inlier_ratio**sample_size
    if all_inliers >= 1:
        return 1
    return int(np.ceil(np.log(1 - confidence) / np.log(1 - all_inliers)))


def ransac(a, b, threshold: float, rng, iterations: int = 100):
    """Random sample consensus for the linear model a x = b: fit a minimal random sample, count
    who agrees, keep the sample with the most agreement, then refit on all who agreed.

    Returns (x, inlier mask). It tolerates more than half the data being wrong, which no loss
    function started from a least squares fit can promise."""
    n, unknowns = a.shape
    best = np.zeros(n, dtype=bool)
    for _ in range(iterations):
        pick = rng.choice(n, unknowns, replace=False)
        try:
            x = np.linalg.solve(a[pick], b[pick])
        except np.linalg.LinAlgError:
            continue  # a degenerate sample, such as two identical points
        inliers = np.abs(a @ x - b) < threshold
        if inliers.sum() > best.sum():
            best = inliers
    return least_squares(a[best], b[best]), best


def ransac_plane(points: np.ndarray, threshold: float, rng, iterations: int = 60):
    """RANSAC for the ground: a plane n . p = offset through three points, all candidates scored
    at once. Returns ((normal, offset), inlier mask)."""
    picks = rng.integers(0, len(points), (iterations, 3))
    p0, p1, p2 = (points[picks[:, i]] for i in range(3))
    normals = np.cross(p1 - p0, p2 - p0)
    length = np.linalg.norm(normals, axis=1)
    normals = normals / np.maximum(length, 1e-12)[:, None]
    offsets = (normals * p0).sum(1)
    # A check from what we know about the world: the road is close to horizontal. Without it a
    # wall or the side of a truck can win the vote.
    valid = (length > 1e-9) & (np.abs(normals[:, 2]) > 0.95)
    if not valid.any():
        raise ValueError("no sample gave a plausible ground plane")
    normals, offsets = normals[valid], offsets[valid]
    score = (np.abs(points @ normals.T - offsets) < threshold).sum(0)
    best = score.argmax()
    inliers = np.abs(points @ normals[best] - offsets[best]) < threshold
    # Refit on every inlier: the smallest singular vector of the centred points is the normal.
    centre = points[inliers].mean(0)
    normal = np.linalg.svd(points[inliers] - centre, full_matrices=False)[2][-1]
    normal = normal if normal[2] > 0 else -normal
    offset = normal @ centre
    return (normal, offset), np.abs(points @ normal - offset) < threshold


def hough_lines(points: np.ndarray, angles: int = 180, rho_step: float = 0.25):
    """The Hough transform: every point votes for every line (theta, rho) through it, where
    x cos(theta) + y sin(theta) = rho; peaks in the vote table are lines. Returns the strongest
    (theta, rho, votes). Unlike RANSAC it finds all the lines in one pass, but its memory grows
    exponentially with the number of model parameters."""
    theta = np.linspace(0, np.pi, angles, endpoint=False)
    rho = points[:, :1] * np.cos(theta) + points[:, 1:2] * np.sin(theta)
    bins = np.round(rho / rho_step).astype(int)
    low = bins.min()
    table = np.zeros((bins.max() - low + 1, angles), dtype=int)
    np.add.at(table, (bins - low, np.broadcast_to(np.arange(angles), bins.shape)), 1)
    r, t = np.unravel_index(table.argmax(), table.shape)
    return theta[t], (r + low) * rho_step, int(table[r, t])


def gp_predict(x, y, x_new, length: float, signal: float = 1.0, noise: float = 0.1):
    """Gaussian process regression with a squared-exponential kernel: (mean, std) at x_new.

    It gives an uncertainty that grows where there is no data, such as across a gap. The solve
    is O(n^3), which is why it suits hundreds of points, not millions."""

    def kernel(u, v):
        return signal**2 * np.exp(-0.5 * (u[:, None] - v[None, :]) ** 2 / length**2)

    mean = y.mean()
    k = kernel(x, x) + noise**2 * np.eye(len(x))
    chol = np.linalg.cholesky(k)
    alpha = np.linalg.solve(chol.T, np.linalg.solve(chol, y - mean))
    cross = kernel(x, x_new)
    v = np.linalg.solve(chol, cross)
    variance = signal**2 - (v**2).sum(0)
    return mean + cross.T @ alpha, np.sqrt(np.maximum(variance, 0))
