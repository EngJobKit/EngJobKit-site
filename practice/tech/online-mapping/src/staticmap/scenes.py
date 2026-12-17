"""Random road scenes in the vehicle's own frame: the data the learned models are trained and
scored on.

The drive in sensors.py is one fixed road. A learned model needs thousands of different ones, so
here a scene is drawn from a distribution: a road whose curvature changes along it, lane lines of
both kinds, a truck at some offset and heading, worn paint, vehicles that hide the road, and a
prior map that may be out of date. The sensor view is a bird's-eye-view (BEV) raster.

Frame: x forward, y left, metres, the truck at the origin.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

X_MAX, Y_HALF, CELL = 48.0, 12.0, 0.5
ROWS, COLS = int(X_MAX / CELL), int(2 * Y_HALF / CELL)  # 96 cells ahead, 48 across
POINTS = 10  # a line is stored as 10 points
LINE_X = np.linspace(2.0, 46.0, POINTS)
MAX_LINES = 6
LAYOUT_X = np.arange(4.0, 49.0, 4.0)  # where the road-ahead models read a line
PAINT, ASPHALT = 0.62, 0.18  # mean brightness


@dataclass
class Road:
    s: np.ndarray  # arc length along the road, from 10 m behind the truck
    x: list[np.ndarray]  # for each painted line, its x and y in the truck's frame
    y: list[np.ndarray]
    centre: float  # lateral position of the road's centre line


def draw_road(rng, lanes: int | None = None, sharpness: float = 1.0) -> Road:
    """A road with lanes, as a road designer draws it: straight stretches and curves joined by
    transitions in which curvature changes linearly (a clothoid)."""
    step = 0.5
    s = np.arange(-10.0, 90.0 + step, step)

    def curvature():
        if rng.random() < 0.35:
            return 0.0
        return sharpness * rng.choice([-1, 1]) * rng.uniform(1 / 600, 1 / 150)

    knots, values = [s[0]], [curvature()]
    position = rng.uniform(5, 40)
    for _ in range(rng.integers(1, 4)):
        length = rng.uniform(15, 40)
        knots += [position, position + length]
        values += [values[-1], curvature()]
        position += length + rng.uniform(5, 30)
    theta = np.cumsum(np.interp(s, knots, values)) * step
    at_truck = int(np.argmin(np.abs(s)))
    theta -= theta[at_truck]  # the road runs along x where the truck is
    x, y = np.cumsum(np.cos(theta)) * step, np.cumsum(np.sin(theta)) * step
    x, y = x - x[at_truck], y - y[at_truck]

    lanes = lanes or int(rng.choice([2, 3, 4], p=[0.25, 0.5, 0.25]))
    width = rng.uniform(3.2, 3.9)
    offsets = (np.arange(lanes + 1) - lanes / 2) * width
    lane = int(rng.integers(lanes))
    lateral = offsets[lane] + width / 2 + rng.uniform(-0.7, 0.7)  # where the truck is
    yaw = rng.normal(0, 0.02)
    c, sn = np.cos(-yaw), np.sin(-yaw)
    xs, ys = [], []
    for d in offsets:
        px, py = x - d * np.sin(theta), y + d * np.cos(theta)  # d to the left of the centre line
        py = py - lateral
        xs.append(c * px - sn * py)
        ys.append(sn * px + c * py)
    return Road(s, xs, ys, centre=-lateral)


def sample(road: Road, index: int, at: np.ndarray) -> np.ndarray:
    """The y of one line at the given x (x is increasing along a line)."""
    return np.interp(at, road.x[index], road.y[index])


def layout(rng, sharpness: float = 1.0) -> np.ndarray:
    """(4, 12): the y of a three-lane road's four lines at x = 4, 8, ... 48. What the road-ahead
    models learn to complete. `sharpness` scales the curvature."""
    road = draw_road(rng, lanes=3, sharpness=sharpness)
    return np.array([sample(road, i, LAYOUT_X) for i in range(4)])


@dataclass
class Scene:
    bev: np.ndarray  # (3, ROWS, COLS): how many returns, mean and highest brightness per cell
    prior: np.ndarray  # (1, ROWS, COLS): the prior map's lines, or zeros
    lines: np.ndarray  # (n, POINTS, 2) the true lines
    dashed: np.ndarray  # (n,) bool
    prior_lines: np.ndarray  # (m, POINTS, 2) what the prior map says
    points: np.ndarray | None = None  # raw (n, 3) x, y, brightness, kept for the classical baseline


def _prior_lines(rng, kind: str, lines: np.ndarray) -> np.ndarray:
    if kind == "none":
        return np.zeros((0, POINTS, 2))
    prior = lines.copy()
    if kind == "stale":
        # Road works since the survey: one line is now elsewhere beyond some distance.
        moved = int(rng.integers(len(lines)))
        ramp = np.clip((LINE_X - rng.uniform(4, 30)) / 8, 0, 1)
        prior[moved, :, 1] -= rng.choice([-1, 1]) * rng.uniform(0.7, 1.3) * ramp
    # The map is in the world frame; the truck's own pose in it is only known to about 25 cm and
    # 0.7 degrees, which is half a metre at the far end of the view. The prior is never aligned.
    shift, heading = rng.normal(0, 0.25), rng.normal(0, 0.012)
    prior[:, :, 1] += shift + heading * LINE_X + rng.normal(0, 0.04, (len(lines), 1))
    return prior


def _raster(x, y, value, reducer) -> np.ndarray:
    inside = (x >= 0) & (x < X_MAX) & (np.abs(y) < Y_HALF)
    cell = (x[inside] / CELL).astype(int) * COLS + ((y[inside] + Y_HALF) / CELL).astype(int)
    return reducer(cell, value[inside])


def _cell_max(cell, value) -> np.ndarray:
    """The largest value in each cell: sort by (cell, value) and take the last of each cell."""
    order = np.lexsort((value, cell))
    last = np.r_[cell[order][1:] != cell[order][:-1], True]
    out = np.zeros(ROWS * COLS)
    out[cell[order][last]] = value[order][last]
    return out


def draw_prior(lines: np.ndarray) -> np.ndarray:
    out = np.zeros((1, ROWS, COLS), dtype=np.float32)
    for line in lines:
        x = np.arange(0.0, X_MAX, 0.25)
        y = np.interp(x, line[:, 0], line[:, 1])
        inside = np.abs(y) < Y_HALF
        out[0, (x[inside] / CELL).astype(int), ((y[inside] + Y_HALF) / CELL).astype(int)] = 1.0
    return out


def make_scene(
    rng, wear=None, vehicles=None, prior=None, keep_points=False, returns: int = 20_000
) -> Scene:
    """One scene. `wear` is the chance that a 4 m stretch of paint has faded away, `vehicles`
    how many hide part of the road, `prior` is "accurate", "stale" or "none". Leave them out to
    draw them at random."""
    if wear is None:
        wear = rng.uniform(0, 0.6) * (rng.random() < 0.5)
    if vehicles is None:
        vehicles = int(rng.choice([0, 0, 1, 2]))
    prior = prior or str(rng.choice(["accurate", "accurate", "stale", "none"]))
    road = draw_road(rng)
    n_lines = len(road.x)
    dashed = np.array(
        [rng.random() < (0.9 if 0 < i < n_lines - 1 else 0.1) for i in range(n_lines)]
    )

    x = np.sort(X_MAX * rng.random(returns) ** 1.4)  # sparser far away; sorted is faster to look up
    y = rng.uniform(-Y_HALF, Y_HALF, returns)
    brightness = rng.normal(ASPHALT, 0.06, returns)
    on_paint = np.zeros(returns, dtype=bool)
    for i in range(n_lines):
        line_y = np.interp(x, road.x[i], road.y[i])
        slope = np.interp(x, road.x[i][:-1], np.diff(road.y[i]) / np.diff(road.x[i]))
        near = np.abs(y - line_y) < 0.075 * np.sqrt(1 + slope**2)
        along = np.interp(x, road.x[i], road.s) + rng.uniform(0, 9)
        if dashed[i]:
            near &= along % 9.0 < 3.0
        worn = rng.random(30) < wear
        near &= ~worn[np.clip(((along + 10) // 4).astype(int), 0, 29)]
        on_paint |= near
    brightness[on_paint] = rng.normal(PAINT, 0.12, on_paint.sum())
    glint = ~on_paint & (rng.random(returns) < 0.004)
    brightness[glint] = rng.normal(PAINT, 0.1, glint.sum())

    keep = np.ones(returns, dtype=bool)
    for _ in range(vehicles):
        lane = int(rng.integers(n_lines - 1))
        ahead = rng.uniform(8, 40)
        centre_y = (sample(road, lane, [ahead]) + sample(road, lane + 1, [ahead])) / 2
        centre_y = float(centre_y[0])
        corners = np.array(
            [[ahead - 2.25, centre_y - 1.0], [ahead - 2.25, centre_y + 1.0],
             [ahead + 2.25, centre_y - 1.0], [ahead + 2.25, centre_y + 1.0]]
        )  # fmt: skip
        angle = np.arctan2(corners[:, 1], corners[:, 0])
        inside = (np.abs(x - ahead) < 2.25) & (np.abs(y - centre_y) < 1.0)
        hidden = (np.arctan2(y, x) > angle.min()) & (np.arctan2(y, x) < angle.max())
        keep &= ~(hidden & (x > ahead - 2.25) & ~inside)  # the shadow behind it
        brightness[inside] = rng.normal(0.3, 0.15, inside.sum())
    x, y, brightness = x[keep], y[keep], brightness[keep]
    brightness = np.clip(brightness * rng.uniform(0.6, 1.4), 0, 1)

    count = _raster(x, y, brightness, lambda c, v: np.bincount(c, minlength=ROWS * COLS))
    total = _raster(x, y, brightness, lambda c, v: np.bincount(c, v, minlength=ROWS * COLS))
    highest = _raster(x, y, brightness, _cell_max)
    bev = np.stack(
        [np.log1p(count) / 3, total / np.maximum(count, 1), highest]
    ).reshape(3, ROWS, COLS).astype(np.float32)  # fmt: skip

    lines = np.stack(
        [np.column_stack([LINE_X, np.clip(sample(road, i, LINE_X), -Y_HALF, Y_HALF)])
         for i in range(n_lines)]
    )  # fmt: skip
    prior_lines = _prior_lines(rng, prior, lines)
    points = np.column_stack([x, y, brightness]) if keep_points else None
    return Scene(bev, draw_prior(prior_lines), lines, dashed, prior_lines, points)


def with_prior(scene: Scene, kind: str, rng) -> Scene:
    """The same scene with a different prior map: "accurate", "stale" or "none"."""
    lines = _prior_lines(rng, kind, scene.lines)
    return Scene(scene.bev, draw_prior(lines), scene.lines, scene.dashed, lines, scene.points)
