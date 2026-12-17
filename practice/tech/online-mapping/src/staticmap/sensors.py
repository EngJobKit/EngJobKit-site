"""A simulated drive: where the truck really went, and what its sensors reported.

The truck drives the middle lane at 20 m/s and moves right near the end. At 10 Hz it records
wheel odometry, a satellite position and a LiDAR scan. Every sensor is wrong in the way the real
one is: odometry drifts, satellite error is noisy and slowly wandering, LiDAR brightness changes
from scan to scan.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import objects, world
from .geometry import to_local

DT = 0.1
SPEED = 20.0
GROUND, PAINT, OBJECT = 0, 1, 2  # truth labels, used only for scoring


@dataclass(frozen=True)
class Scan:
    points: np.ndarray  # (n, 3) in the vehicle frame: x forward, y left, z up
    intensity: np.ndarray  # (n,) 0 to 1
    truth: np.ndarray  # (n,) GROUND, PAINT or OBJECT


@dataclass(frozen=True)
class Drive:
    poses: np.ndarray  # (t, 3) the true x, y, yaw
    odometry: np.ndarray  # (t, 2) measured speed and yaw rate from each pose to the next
    gps: np.ndarray  # (t, 2) measured x, y
    scans: list[Scan]


def path_offset(s):
    """The truck's d: a smooth lane change to the right between s=215 and s=250."""
    p = np.clip((s - 215.0) / 35.0, 0.0, 1.0)
    return -3.6 * p * p * (3 - 2 * p)


def true_poses(length: float = 300.0) -> np.ndarray:
    s = np.arange(0.0, length + 1e-9, SPEED * DT)
    x, y = world.to_world(s, path_offset(s))
    dx, dy = np.gradient(x), np.gradient(y)
    return np.column_stack([x, y, np.arctan2(dy, dx)])


def odometry(poses: np.ndarray, rng) -> np.ndarray:
    """Speed reads 1% high and the gyro has a constant bias, so integrating them drifts."""
    step = np.diff(poses, axis=0)
    speed = np.hypot(step[:, 0], step[:, 1]) / DT
    yaw_rate = step[:, 2] / DT
    speed = speed * 1.01 + rng.normal(0, 0.2, len(speed))
    yaw_rate = yaw_rate + 0.004 + rng.normal(0, 0.005, len(yaw_rate))
    return np.column_stack([speed, yaw_rate])


def gps(poses: np.ndarray, rng) -> np.ndarray:
    """White noise on top of a bias that wanders (first-order Gauss-Markov). The wander is what
    hurts: averaging more readings doesn't remove it."""
    bias = np.zeros((len(poses), 2))
    bias[0] = rng.normal(0, 0.5, 2)
    for k in range(1, len(poses)):
        bias[k] = 0.99 * bias[k - 1] + rng.normal(0, 0.07, 2)
    return poses[:, :2] + bias + rng.normal(0, 0.9, (len(poses), 2))


def _ground(pose, rng, n=3500):
    """Returns from the road surface, denser near the truck."""
    x = -10.0 + 50.0 * rng.random(n) ** 1.3
    y = rng.uniform(-9.0, 9.0, n)
    c, s = np.cos(pose[2]), np.sin(pose[2])
    road_s, road_d = world.to_road(pose[0] + c * x - s * y, pose[1] + s * x + c * y)
    paint = world.is_paint(road_s, road_d)
    intensity = rng.normal(0.18, 0.06, n)
    intensity[paint] = rng.normal(0.62, 0.12, paint.sum())
    glint = ~paint & (rng.random(n) < 0.004)  # water and metal look like paint
    intensity[glint] = rng.normal(0.65, 0.1, glint.sum())
    z = 0.012 * x + 0.015 * y + rng.normal(0, 0.02, n)  # a tilted plane
    truth = np.where(paint, PAINT, GROUND)
    return np.column_stack([x, y, z]), intensity, truth


def _object_returns(pose, shapes, time, rng):
    for item, shape in shapes:
        s = item.s + item.speed * time
        centre = np.array(world.to_world(s, item.d))
        near = to_local(pose, centre[None])[0]
        if not (-12.0 < near[0] < 42.0 and abs(near[1]) < 16.0):
            continue
        n = max(6, int(90 / (1 + (np.hypot(*near) / 14.0) ** 2)))  # fewer points far away
        local, intensity = objects.observe(shape, n, rng)
        heading = world.centre_heading(s)
        c, sn = np.cos(heading), np.sin(heading)
        xy = local[:, :2] @ np.array([[c, sn], [-sn, c]]) + centre
        xy = to_local(pose, xy)
        z = local[:, 2] + 0.012 * xy[:, 0] + 0.015 * xy[:, 1]
        yield np.column_stack([xy, z]), intensity, np.full(n, OBJECT)


def simulate(seed: int = 0) -> Drive:
    rng = np.random.default_rng(seed)
    poses = true_poses()
    shapes = []
    for item in world.items():
        shape = objects.new_object(item.kind, rng)
        if item.kind == "barrier":
            shape["length"] = 24.0
        if item.kind == "vegetation":
            shape.update(spread=rng.uniform(0.4, 0.8), stretch=1.0)
        shapes.append((item, shape))
    scans = []
    for k, pose in enumerate(poses):
        parts = [_ground(pose, rng), *_object_returns(pose, shapes, k * DT, rng)]
        points, intensity, truth = (np.concatenate(part) for part in zip(*parts, strict=True))
        gain = rng.uniform(0.6, 1.4)  # why a fixed brightness threshold struggles
        scans.append(Scan(points, np.clip(intensity * gain, 0, 1), truth))
    return Drive(poses, odometry(poses, rng), gps(poses, rng), scans)
