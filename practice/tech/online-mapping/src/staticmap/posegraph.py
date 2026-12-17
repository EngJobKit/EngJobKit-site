"""Offline smoothing: estimate every pose of a drive at once, from all of its measurements.

A filter only knows the past. After the drive, each pose can also use the future, which is how
map makers and auto-labeling pipelines get better positions than the vehicle had live. The poses
are the variables of a factor graph; each measurement is a factor tying one or two of them. The
most likely poses solve a nonlinear least squares problem, here by Gauss-Newton.
"""

from __future__ import annotations

import numpy as np

from .geometry import rotation, wrap
from .robust import huber_weights


def relative(a, b):
    """Pose b as seen from pose a, and the Jacobians with respect to a and to b."""
    r = rotation(a[2])
    c, s = r[0, 0], r[1, 0]
    offset = b[:2] - a[:2]
    value = np.array([*(r.T @ offset), wrap(b[2] - a[2])])
    ja, jb = -np.eye(3), np.eye(3)
    ja[:2, :2], jb[:2, :2] = -r.T, r.T
    ja[:2, 2] = np.array([[-s, c], [-c, -s]]) @ offset
    return value, ja, jb


def add_factor(h, g, error, information, blocks):
    """Add one measurement to the normal equations: J^T W J into h, J^T W e into g. `blocks` is
    [(pose number, the Jacobian of the error with respect to that pose)]."""
    for i, ji in blocks:
        g[3 * i : 3 * i + 3] += ji.T @ (information * error)
        for j, jj in blocks:
            h[3 * i : 3 * i + 3, 3 * j : 3 * j + 3] += ji.T @ (information[:, None] * jj)


def optimize(initial, odometry, dt, gps, observations, iterations=10, damping=1e-6):
    """initial: (t, 3) a first guess. odometry: (t-1, 2) speed and yaw rate. gps: (t, 2).
    observations: per pose, a list of (measured xy in the vehicle frame, landmark world xy).

    Each factor adds J^T W J to the matrix and J^T W e to the vector. The Huber weight takes the
    pull out of a bad measurement, such as a wrong landmark match."""
    poses = np.array(initial, dtype=float)
    n = len(poses)
    for _ in range(iterations):
        h = damping * np.eye(3 * n)
        g = np.zeros(3 * n)

        motion_information = 1 / np.array([0.05, 0.02, 0.003]) ** 2
        for k, (speed, yaw_rate) in enumerate(odometry):
            step, turn = speed * dt, yaw_rate * dt
            measured = np.array([step * np.cos(turn / 2), step * np.sin(turn / 2), turn])
            value, ja, jb = relative(poses[k], poses[k + 1])
            error = value - measured
            error[2] = wrap(error[2])
            add_factor(h, g, error, motion_information, [(k, ja), (k + 1, jb)])
        for k in range(n):
            error = poses[k, :2] - gps[k]
            weight = huber_weights(np.linalg.norm(error), 1.5) / 1.1**2
            add_factor(h, g, error, np.full(2, weight), [(k, np.eye(2, 3))])
            for measured, landmark in observations[k]:
                # A landmark is a fixed "pose": only the vehicle's side has a Jacobian.
                value, ja, _ = relative(poses[k], np.array([*landmark, 0.0]))
                error = value[:2] - measured
                weight = huber_weights(np.linalg.norm(error), 0.5) / 0.25**2
                add_factor(h, g, error, np.full(2, weight), [(k, ja[:2])])
        step = -np.linalg.solve(h, g)  # real solvers exploit the sparsity of h
        poses += step.reshape(n, 3)
        poses[:, 2] = wrap(poses[:, 2])
        if np.abs(step).max() < 1e-4:
            break
    return poses
