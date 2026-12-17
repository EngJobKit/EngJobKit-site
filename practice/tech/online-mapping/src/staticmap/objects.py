"""Point clouds of the things beside a road: used by the simulated LiDAR, and to make training
data for the classifier.

An object has a fixed shape (new_object); each look at it (observe) samples different points. That
difference matters for evaluation: see `staticmap leakage`.
"""

from __future__ import annotations

import numpy as np

KINDS = ("pole", "sign", "vehicle", "vegetation", "barrier")
STATIC_KINDS = ("pole", "sign", "barrier")  # what belongs in a map


def new_object(kind: str, rng: np.random.Generator) -> dict:
    """Random dimensions for one object."""
    u = rng.uniform
    if kind == "pole":
        return {"kind": kind, "radius": u(0.1, 0.2), "height": u(2.5, 7.0)}
    if kind == "sign":
        return {"kind": kind, "post": u(1.8, 2.6), "width": u(0.5, 1.3), "plate": u(0.5, 1.2)}
    if kind == "vehicle":
        return {"kind": kind, "length": u(3.8, 6.0), "width": u(1.7, 2.3), "height": u(1.4, 2.8)}
    if kind == "vegetation":
        # Some are thin trunks and some are hedges: the hard cases next to poles and barriers.
        return {"kind": kind, "spread": u(0.15, 0.8), "height": u(0.8, 3.5), "stretch": u(1, 3)}
    if kind == "barrier":
        return {"kind": kind, "length": u(3.0, 30.0), "height": u(0.7, 1.3)}
    raise ValueError(f"unknown kind {kind!r}")


def observe(obj: dict, n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """n points (x along the object, y across it, z up) with their intensities."""
    u = rng.uniform
    intensity = rng.normal(0.3, 0.12, n)
    kind = obj["kind"]
    if kind == "pole":
        angle = u(0, 2 * np.pi, n)
        x, y = obj["radius"] * np.cos(angle), obj["radius"] * np.sin(angle)
        z = u(0, obj["height"], n)
    elif kind == "sign":
        plate = rng.random(n) < 0.6
        angle = u(0, 2 * np.pi, n)
        x = np.where(plate, 0.0, 0.08 * np.cos(angle))
        y = np.where(plate, u(-0.5, 0.5, n) * obj["width"], 0.08 * np.sin(angle))
        z = np.where(plate, obj["post"] + u(0, obj["plate"], n), u(0, obj["post"], n))
        intensity[plate] = rng.normal(0.85, 0.08, plate.sum())  # retroreflective
    elif kind == "vehicle":
        length, width, height = obj["length"], obj["width"], obj["height"]
        face = rng.integers(0, 3, n)  # a side, an end or the roof
        x = u(-length / 2, length / 2, n)
        y = u(-width / 2, width / 2, n)
        z = u(0.3, height, n)
        y = np.where(face == 0, rng.choice([-1, 1], n) * width / 2, y)
        x = np.where(face == 1, rng.choice([-1, 1], n) * length / 2, x)
        z = np.where(face == 2, height, z)
    elif kind == "vegetation":
        x = rng.normal(0, obj["spread"] * obj["stretch"], n)
        y = rng.normal(0, obj["spread"], n)
        z = u(0, obj["height"], n)
    else:  # barrier
        x = u(-0.5, 0.5, n) * obj["length"]
        y = rng.normal(0, 0.04, n)
        z = u(0.3, obj["height"], n)
        intensity = rng.normal(0.45, 0.15, n)
    points = np.column_stack([x, y, z]) + rng.normal(0, 0.02, (n, 3))
    return points, np.clip(intensity, 0.0, 1.0)


def occlude(points: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """A mask that hides part of an object, as another object in front of it would: everything
    above a height, or everything past one end."""
    axis = 2 if rng.random() < 0.5 else 0
    values = points[:, axis]
    cut = np.quantile(values, rng.uniform(0.35, 0.8))
    return values <= cut
