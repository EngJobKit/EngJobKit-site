"""Turning a cluster of 3D points into numbers a classifier can use, and building the training
set."""

from __future__ import annotations

import numpy as np

from . import objects
from .cluster import voxel_downsample

NAMES = (
    "linearity",
    "planarity",
    "scatter",
    "verticality",
    "height",
    "top",
    "length",
    "width",
    "intensity",
)
VOXEL = 0.2


def shape_features(points: np.ndarray, intensity: np.ndarray) -> np.ndarray:
    """PCA of the cluster. With eigenvalues l1 >= l2 >= l3 of the covariance:
    a line has one large (linearity), a surface two (planarity), a bush three (scatter)."""
    points, _ = voxel_downsample(points, VOXEL)  # so near and far objects look alike
    values, vectors = np.linalg.eigh(np.cov(points.T))  # ascending order
    l3, l2, l1 = np.maximum(values, 1e-9)
    flat = points[:, :2] - points[:, :2].mean(0)
    axes = np.linalg.eigh(np.cov(flat.T))[1]
    width, length = np.ptp(flat @ axes, axis=0)
    return np.array(
        [
            (l1 - l2) / l1,
            (l2 - l3) / l1,
            l3 / l1,
            abs(vectors[2, 2]),  # how upright the main axis is
            np.ptp(points[:, 2]),
            points[:, 2].max(),
            max(length, width),
            min(length, width),
            intensity.mean(),
        ]
    )


def dataset(n_objects: int, views: int, seed: int):
    """(x, y, group): `views` observations of each of `n_objects` random objects. `group` is the
    object's number: all views of one object must land on the same side of a train/test split."""
    rng = np.random.default_rng(seed)
    x, y, group = [], [], []
    for i in range(n_objects):
        label = int(rng.integers(len(objects.KINDS)))
        shape = objects.new_object(objects.KINDS[label], rng)
        for _ in range(views):
            # The training data has to look like what the pipeline will serve: from a sparse
            # single view to many scans piled up, blurred by localization error.
            points, intensity = objects.observe(shape, int(np.exp(rng.uniform(3.0, 7.0))), rng)
            points[:, :2] += rng.normal(0, rng.uniform(0, 0.15), (len(points), 2))
            if rng.random() < 0.4:
                keep = objects.occlude(points, rng)
                if keep.sum() >= 8:
                    points, intensity = points[keep], intensity[keep]
            # Brightness varies between sensors and weather; don't let a model lean on it.
            intensity = np.clip(intensity * rng.uniform(0.6, 1.4), 0, 1)
            x.append(shape_features(points, intensity))
            y.append(label)
            group.append(i)
    return np.array(x), np.array(y), np.array(group)
