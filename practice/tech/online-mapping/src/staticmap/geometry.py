"""Rigid transforms, point cloud registration (Kabsch and ICP) and homographies.

A 2D pose is (x, y, yaw). The same ideas in 3D use a rotation matrix or a quaternion and are
called SE(3); this is SE(2).
"""

from __future__ import annotations

import numpy as np


def rotation(yaw: float) -> np.ndarray:
    c, s = np.cos(yaw), np.sin(yaw)
    return np.array([[c, -s], [s, c]])


def wrap(angle):
    """An angle in [-pi, pi). Forgetting this is the classic bug in any filter or optimizer:
    359 degrees minus 1 degree is -2 degrees, not 358."""
    return (angle + np.pi) % (2 * np.pi) - np.pi


def to_world(pose, points: np.ndarray) -> np.ndarray:
    """Points (n, 2) in the frame of `pose` to the world frame: R p + t."""
    return points @ rotation(pose[2]).T + pose[:2]


def to_local(pose, points: np.ndarray) -> np.ndarray:
    """The inverse: R^T (p - t)."""
    return (points - pose[:2]) @ rotation(pose[2])


def nearest(source: np.ndarray, target: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """For each source point, the index of the closest target point and the distance. Brute
    force; a k-d tree makes this O(log n) per query."""
    squared = (source**2).sum(1)[:, None] - 2 * source @ target.T + (target**2).sum(1)[None, :]
    index = squared.argmin(1)
    return index, np.sqrt(np.maximum(squared[np.arange(len(source)), index], 0.0))


def kabsch(source: np.ndarray, target: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The rotation R and translation t that minimize sum |R source_i + t - target_i|^2, when
    point i of one corresponds to point i of the other. Closed form, from the SVD of the
    cross-covariance (Kabsch, or Umeyama without scale)."""
    source_mean, target_mean = source.mean(0), target.mean(0)
    u, _, vt = np.linalg.svd((source - source_mean).T @ (target - target_mean))
    fix = np.eye(source.shape[1])
    fix[-1, -1] = np.sign(np.linalg.det(vt.T @ u.T))  # a rotation, never a mirror image
    r = vt.T @ fix @ u.T
    return r, target_mean - r @ source_mean


def icp(source, target, iterations=50, max_distance=2.0) -> tuple[np.ndarray, np.ndarray]:
    """Iterative closest point, point to point: guess the correspondences (nearest neighbour),
    solve for the transform (Kabsch), move, repeat. It finds the nearest local minimum, so it
    needs a good starting guess."""
    r, t = np.eye(2), np.zeros(2)
    for _ in range(iterations):
        moved = source @ r.T + t
        index, distance = nearest(moved, target)
        keep = distance < max_distance  # reject outliers: things with no partner
        if keep.sum() < 2:
            break
        step_r, step_t = kabsch(moved[keep], target[index[keep]])
        r, t = step_r @ r, step_r @ t + step_t
        if np.linalg.norm(step_t) < 1e-6 and abs(step_r[1, 0]) < 1e-7:
            break
    return r, t


def icp_point_to_line(source, target, normals, iterations=30, max_distance=0.6, damping=1e-3):
    """ICP that only penalizes the distance along each target point's normal, so points may
    slide along a surface. It converges much faster on lines and planes.

    Returns (shift, yaw): the correction of the source about its centroid. Along straight lines
    the longitudinal shift can't be observed at all; `damping` keeps it at zero instead of
    letting noise decide it (the "aperture problem")."""
    centre = source.mean(0)
    local = source - centre
    shift, yaw = np.zeros(2), 0.0
    for _ in range(iterations):
        rotated = local @ rotation(yaw).T
        moved = rotated + centre + shift
        index, distance = nearest(moved, target)
        keep = distance < max_distance
        n = normals[index[keep]]
        residual = (n * (moved[keep] - target[index[keep]])).sum(1)
        turn = np.column_stack([-rotated[keep, 1], rotated[keep, 0]])  # d(moved)/d(yaw)
        jacobian = np.column_stack([n, (n * turn).sum(1)])
        normal_matrix = jacobian.T @ jacobian + damping * len(residual) * np.eye(3)
        step = -np.linalg.solve(normal_matrix, jacobian.T @ residual)
        shift, yaw = shift + step[:2], yaw + step[2]
        if np.abs(step).max() < 1e-6:
            break
    return shift, yaw


def homography(source: np.ndarray, target: np.ndarray) -> np.ndarray:
    """The 3x3 matrix mapping one plane to another, from four or more point pairs (the direct
    linear transform). With a camera and a flat road it turns pixels into metres: inverse
    perspective mapping."""

    def normalize(p):  # centre and scale first, or the system is badly conditioned
        mean, scale = p.mean(0), np.sqrt(2) / p.std(0).mean()
        t = np.array([[scale, 0, -scale * mean[0]], [0, scale, -scale * mean[1]], [0, 0, 1]])
        return np.column_stack([p, np.ones(len(p))]) @ t.T, t

    a, ta = normalize(source)
    b, tb = normalize(target)
    zero = np.zeros_like(a)
    rows = np.concatenate(
        [np.hstack([a, zero, -b[:, :1] * a]), np.hstack([zero, a, -b[:, 1:2] * a])]
    )
    h = np.linalg.svd(rows)[2][-1].reshape(3, 3)  # the null vector: smallest singular value
    h = np.linalg.inv(tb) @ h @ ta
    return h / h[2, 2]


def apply_homography(h: np.ndarray, points: np.ndarray) -> np.ndarray:
    p = np.column_stack([points, np.ones(len(points))]) @ h.T
    return p[:, :2] / p[:, 2:]
