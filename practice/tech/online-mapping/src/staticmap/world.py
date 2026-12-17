"""The ground truth: 320 m of a three-lane road, what stands beside it, and a prior map that
is out of date.

Two coordinate frames are used everywhere:

- world (x, y): metres, fixed to the earth.
- road (s, d): s along the road, d to the left of its centre line. Lane lines are nearly constant
  in d, which turns "find a curve" into "find a number". Real map stacks call this a Frenet frame.

s is measured along x. On a curve this gentle (radius over 1 km) that is off by under 0.5%.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

LENGTH = 320.0
LANE_CENTRES = (3.6, 0.0, -3.6)  # left, middle, right
BOUNDARIES = (-5.4, -1.8, 1.8, 5.4)  # d of the four painted lines
DASHED = (False, True, True, False)
PAINT_HALF_WIDTH = 0.075
DASH, DASH_PERIOD = 3.0, 9.0

# Road works have moved the line at d=+1.8 to the left here. The prior map doesn't know.
MOVED_LINE = 2
WORK_ZONE = (120.0, 200.0)
WORK_SHIFT = 0.9
TAPER = 10.0

# The lane lines stop at a stop line, followed by a crosswalk.
STOP_LINE_S = 286.0
CROSSWALK_S = (290.0, 293.0)
STRIPE, STRIPE_PERIOD = 0.5, 1.2


def centre_y(x):
    return 4e-4 * x**2 - 6e-7 * x**3


def centre_heading(x):
    return np.arctan(8e-4 * x - 18e-7 * x**2)


def to_world(s, d):
    heading = centre_heading(s)
    return s - d * np.sin(heading), centre_y(s) + d * np.cos(heading)


def to_road(x, y):
    """The inverse of to_world: slide s until the offset from the centre line is at right angles
    to it. A few rounds are plenty on a gentle curve."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    s = x
    for _ in range(4):
        heading = centre_heading(s)
        s = s + (x - s) * np.cos(heading) + (y - centre_y(s)) * np.sin(heading)
    heading = centre_heading(s)
    d = -(x - s) * np.sin(heading) + (y - centre_y(s)) * np.cos(heading)
    return s, d


def work_shift(s):
    """How far the moved line is from where the prior map has it, tapering in and out."""
    start, end = WORK_ZONE
    return WORK_SHIFT * np.clip(np.minimum(s - start, end - s) / TAPER + 0.5, 0.0, 1.0)


def line_offset(index: int, s):
    """The true d of painted line `index` at s."""
    moved = work_shift(s) if index == MOVED_LINE else 0.0
    return BOUNDARIES[index] + moved + np.zeros_like(s, dtype=float)


def is_paint(s, d):
    """Whether the ground at (s, d) is painted."""
    s, d = np.asarray(s, dtype=float), np.asarray(d, dtype=float)
    paint = np.zeros(s.shape, dtype=bool)
    for i, dashed in enumerate(DASHED):
        on = (np.abs(d - line_offset(i, s)) < PAINT_HALF_WIDTH) & (s < STOP_LINE_S - 0.5)
        if dashed:
            on &= s % DASH_PERIOD < DASH
        paint |= on
    across = np.abs(d) < BOUNDARIES[-1]
    paint |= (np.abs(s - STOP_LINE_S) < 0.2) & across
    in_crosswalk = (s > CROSSWALK_S[0]) & (s < CROSSWALK_S[1])
    paint |= in_crosswalk & across & ((d - BOUNDARIES[0]) % STRIPE_PERIOD < STRIPE)
    return paint


@dataclass(frozen=True)
class Item:
    """Something standing beside or on the road, at (s, d) when the drive starts."""

    kind: str  # "pole", "sign", "vehicle", "vegetation" or "barrier"
    s: float
    d: float
    speed: float = 0.0  # m/s along the road; only moving vehicles have one


def items() -> list[Item]:
    """What is really there."""
    out = [Item("pole", s, -8.0) for s in np.arange(12.0, LENGTH, 24.0)]
    out += [Item("sign", s, 8.0) for s in (20.0, 62.0, 105.0, 170.0, 245.0, 295.0)]
    out += [Item("barrier", 80.0, 9.8), Item("barrier", 222.0, -10.0)]
    out += [Item("vehicle", 135.0, -7.0), Item("vehicle", 260.0, -7.0)]  # parked
    out += [Item("vegetation", s, 11.5) for s in np.arange(8.0, LENGTH, 19.0)]
    # Two vehicles driving: they must not end up in the map.
    out += [Item("vehicle", 25.0, 3.6, speed=22.0), Item("vehicle", 50.0, -3.6, speed=17.0)]
    return out


@dataclass(frozen=True)
class PriorMap:
    """The map the vehicle carries: surveyed some time ago."""

    lines: list[np.ndarray]  # each (n, 2) world points, one per metre
    landmarks: np.ndarray  # (n, 2) world positions of poles and signs


def prior_map() -> PriorMap:
    """The old survey. Since then the works moved a line, a sign was added at s=245 and a pole
    at s=202 on the left was taken down."""
    s = np.arange(0.0, STOP_LINE_S, 1.0)
    lines = [np.column_stack(to_world(s, np.full_like(s, d))) for d in BOUNDARIES]
    marks = [(i.s, i.d) for i in items() if i.kind in ("pole", "sign") and i.s != 245.0]
    marks.append((202.0, 8.0))
    s_mark, d_mark = np.array(marks).T
    return PriorMap(lines=lines, landmarks=np.column_stack(to_world(s_mark, d_mark)))


def true_lines() -> list[np.ndarray]:
    """The painted lines as they are today, for scoring."""
    s = np.arange(0.0, STOP_LINE_S, 1.0)
    return [np.column_stack(to_world(s, line_offset(i, s))) for i in range(len(BOUNDARIES))]
