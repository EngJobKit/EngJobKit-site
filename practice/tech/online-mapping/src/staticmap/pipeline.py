"""From a drive's sensor readings to a map of the road, and how that differs from the prior map.

Stages: segment each scan, localize, pile the paint up in the world, find the markings, look for
changes, and find the static objects. Truth is only used to score.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import features, objects, world
from .association import match, viterbi
from .cluster import dbscan, gmm, log_gaussian, otsu, voxel_downsample
from .filters import VehicleEKF, add_evidence, log_odds, probability
from .geometry import icp_point_to_line, to_world, wrap
from .metrics import line_ap
from .models import GradientBoosting
from .posegraph import optimize
from .robust import huber_fit, ransac, ransac_plane
from .sensors import DT, GROUND, OBJECT, PAINT, Drive, simulate

# ---- each scan: what is ground, and what on it is paint --------------------------------------


def paint_threshold(values: np.ndarray, method: str, rng) -> float:
    """The brightness above which a ground return counts as paint."""
    if method == "fixed":
        return 0.4
    if method == "otsu":
        return otsu(values)
    # A two-component mixture: cut where the bright component becomes the likelier one.
    weights, means, covs, _ = gmm(values[:, None], 2, rng, iterations=40, tol=1e-5)
    bright = int(means[:, 0].argmax())
    grid = np.linspace(means.min(), means.max(), 200)[:, None]
    logs = [np.log(weights[j]) + log_gaussian(grid, means[j], covs[j]) for j in range(2)]
    likelier = logs[bright] > logs[1 - bright]
    return float(grid[likelier.argmax(), 0]) if likelier.any() else float(means.max())


@dataclass
class Segmented:
    ground: list[np.ndarray]  # a mask per scan
    planes: list[tuple]  # (normal, offset) per scan
    paint: list[np.ndarray]  # a mask per scan


def segment(drive: Drive, method: str = "gmm", seed: int = 0) -> Segmented:
    rng = np.random.default_rng(seed)
    out = Segmented([], [], [])
    for scan in drive.scans:
        plane, ground = ransac_plane(scan.points, 0.08, rng)
        paint = np.zeros(len(ground), dtype=bool)
        paint[ground] = scan.intensity[ground] > paint_threshold(
            scan.intensity[ground], method, rng
        )
        out.ground.append(ground)
        out.planes.append(plane)
        out.paint.append(paint)
    return out


def mask_score(predicted: list, truth: list) -> dict:
    p, t = np.concatenate(predicted), np.concatenate(truth)
    hit = (p & t).sum()
    precision, recall = hit / max(p.sum(), 1), hit / max(t.sum(), 1)
    f1 = 2 * precision * recall / max(precision + recall, 1e-12)
    return {"precision": float(precision), "recall": float(recall), "f1": float(f1)}


# ---- localization ---------------------------------------------------------------------------


def pole_candidates(scan, ground: np.ndarray) -> np.ndarray:
    """Narrow, tall clusters in one scan: the centres, in the vehicle frame."""
    points = scan.points[~ground]
    if len(points) < 5:
        return np.empty((0, 2))
    labels = dbscan(points[:, :2], 0.8, 5)
    found = []
    for c in range(labels.max() + 1):
        cluster = points[labels == c]
        if np.ptp(cluster[:, :2], axis=0).max() < 1.6 and np.ptp(cluster[:, 2]) > 1.5:
            found.append(cluster[:, :2].mean(0))
    return np.array(found).reshape(-1, 2)


def localize(drive: Drive, prior, detections, gps=True, landmarks=True):
    """Run the EKF along the drive. Returns the poses, and for each the (detection, landmark)
    pairs it used."""
    # The first GPS fix, and the true heading knocked off by about a degree.
    start = [*drive.gps[0], drive.poses[0, 2] + 0.02]
    ekf = VehicleEKF(start, np.diag([1.5, 1.5, 0.05]) ** 2)
    poses, used = np.zeros_like(drive.poses), []
    for k in range(len(poses)):
        if k:
            ekf.drive(*drive.odometry[k - 1], DT)
        if gps:
            ekf.position(drive.gps[k], 1.1)
        pairs = []
        if landmarks and len(detections[k]):
            near = prior.landmarks[np.linalg.norm(prior.landmarks - ekf.x[:2], axis=1) < 50]
            # The cost is the Mahalanobis distance: the miss measured in standard deviations.
            cost = np.zeros((len(detections[k]), len(near)))
            for j, landmark in enumerate(near):
                expected, h = ekf.landmark_model(landmark)
                spread = np.linalg.inv(h @ ekf.p @ h.T + 0.4**2 * np.eye(2))
                miss = detections[k] - expected
                cost[:, j] = np.sqrt((miss @ spread * miss).sum(1))
            for i, j in match(cost, gate=3.0):  # 3 sigma: about 99% of true matches
                ekf.landmark(detections[k][i], near[j], 0.4)
                pairs.append((detections[k][i], near[j]))
        poses[k] = ekf.x
        used.append(pairs)
    return poses, used


def dead_reckoning(drive: Drive) -> np.ndarray:
    return localize(drive, None, None, gps=False, landmarks=False)[0]


def pose_error(poses, truth) -> dict:
    distance = np.linalg.norm(poses[:, :2] - truth[:, :2], axis=1)
    heading = wrap(poses[:, 2] - truth[:, 2])
    return {
        "rmse": float(np.sqrt((distance**2).mean())),
        "max": float(distance.max()),
        "heading_deg": float(np.degrees(np.sqrt((heading**2).mean()))),
    }


# ---- markings -------------------------------------------------------------------------------


def accumulate_raw(drive: Drive, paint: list, poses, which: slice = slice(None)) -> np.ndarray:
    """The paint returns of some scans, in the world frame."""
    scans = zip(drive.scans[which], paint[which], poses[which], strict=True)
    return np.concatenate([to_world(pose, scan.points[mask, :2]) for scan, mask, pose in scans])


def accumulate(drive: Drive, paint: list, poses: np.ndarray) -> np.ndarray:
    """Every paint return in the world frame, thinned to one point per 0.2 m cell. Cells seen
    only once are dropped: a single glint doesn't repeat, paint does."""
    cells, count = voxel_downsample(accumulate_raw(drive, paint, poses), 0.2)
    return cells[count >= 2]


def transverse_markings(s: np.ndarray, d: np.ndarray):
    """The stop line and crosswalk, told apart from lane lines by shape. Returns (stop line s or
    None, crosswalk (s0, s1) or None, mask of the points they use)."""
    labels = dbscan(np.column_stack([s, d]), 0.45, 5)
    stop, stripes, used = None, [], np.zeros(len(s), dtype=bool)
    for c in range(labels.max() + 1):
        inside = labels == c
        length, width = np.ptp(s[inside]), np.ptp(d[inside])
        if width > 5.0 and length < 1.5:
            stop, used = float(np.median(s[inside])), used | inside
        elif 1.8 < length < 4.0 and width < 1.0:
            stripes.append(inside)
    # Crosswalk stripes lie side by side; a lane line's dashes don't.
    centres = np.array([s[m].mean() for m in stripes])
    walk = [
        m for m, c in zip(stripes, centres, strict=True) if (np.abs(centres - c) < 0.8).sum() > 3
    ]
    crosswalk = None
    if walk:
        all_walk = np.logical_or.reduce(walk)
        crosswalk, used = (float(s[all_walk].min()), float(s[all_walk].max())), used | all_walk
    return stop, crosswalk, used


def lane_segments(s, d, rng, window: float = 20.0, step: float = 10.0):
    """In each window along the road: group the paint into lines (DBSCAN, with s shrunk so the
    gaps of a dashed line don't split it), then fit d = a + b u + c u^2 to each group, with
    RANSAC to drop outliers and a Huber refit."""
    for start in np.arange(s.min(), s.max() - step, step):
        inside = (s >= start) & (s < start + window)
        if inside.sum() < 15:
            continue
        ws, wd = s[inside], d[inside]
        labels = dbscan(np.column_stack([ws / 20.0, wd]), 0.45, 6)
        pieces = []
        for c in range(labels.max() + 1):
            cs, cd = ws[labels == c], wd[labels == c]
            if len(cs) < 15 or np.ptp(cs) < 8:
                continue
            u = cs - (start + window / 2)
            a = np.column_stack([np.ones_like(u), u, u**2])
            _, inliers = ransac(a, cd, 0.2, rng, iterations=30)
            coefficients = huber_fit(a[inliers], cd[inliers], 0.1)
            at = np.arange(np.ceil(cs.min()), np.floor(cs.max()) + 1)
            u = at - (start + window / 2)
            fitted = np.column_stack([np.ones_like(u), u, u**2]) @ coefficients
            weight = 1.05 - np.abs(u) / window * 2  # trust the middle of a window most
            pieces.append((at.astype(int), fitted, weight))
        yield pieces


@dataclass
class Line:
    s: np.ndarray
    d: np.ndarray
    points: np.ndarray  # world (n, 2)
    dashed: bool
    score: float  # confidence, for average precision


def join_cost(track: dict, at: np.ndarray, fitted: np.ndarray) -> float:
    """How badly a window's piece fits a line found so far. Where they overlap, the mean gap in
    d. Across a short stretch with no paint, the step from one end to the other, discounted
    because a line may be moving sideways there."""
    shared = [
        abs(f - track[s][0] / track[s][1]) for s, f in zip(at, fitted, strict=True) if s in track
    ]
    if shared:
        return float(np.mean(shared))
    end = max(track)
    if 0 < at[0] - end <= 12:
        return float(abs(fitted[0] - track[end][0] / track[end][1]) / 2)
    return np.inf


def join_segments(windows) -> list[dict]:
    """Link the windows' pieces into lines, matching all of a window's pieces to all tracks at
    once, so two pieces can't claim one line. Tracks are {s: [sum of weight * d, sum of weight]}.
    """
    tracks: list[dict] = []
    for pieces in windows:
        cost = np.array([[join_cost(t, at, f) for t in tracks] for at, f, _ in pieces])
        found = dict(match(cost, gate=0.6))
        for i, (at, fitted, weight) in enumerate(pieces):
            if i not in found:
                found[i] = len(tracks)
                tracks.append({})
            for s, f, w in zip(at, fitted, weight, strict=True):
                total = tracks[found[i]].setdefault(int(s), [0.0, 0.0])
                total[0] += w * f
                total[1] += w
    return tracks


def find_lines(cells: np.ndarray, seed: int = 0):
    """(lines, stop line s, crosswalk) from the accumulated paint."""
    rng = np.random.default_rng(seed)
    s, d = world.to_road(cells[:, 0], cells[:, 1])  # the prior map's reference line
    on_road = np.abs(d) < 8
    s, d = s[on_road], d[on_road]
    stop, crosswalk, used = transverse_markings(s, d)
    lane = ~used & (s < (stop - 0.4 if stop else np.inf))
    lines = []
    for track in join_segments(lane_segments(s[lane], d[lane], rng)):
        at = np.array(sorted(k for k in track if 0 <= k < world.STOP_LINE_S))
        if len(at) < 30:
            continue
        offset = np.array([track[k][0] / track[k][1] for k in at])
        # The share of each metre of the line that has paint: dashed lines have gaps.
        near = np.abs(d[lane] - np.interp(s[lane], at, offset)) < 0.3
        covered = np.isin(at, np.floor(s[lane][near]).astype(int)).mean()
        lines.append(
            Line(
                s=at,
                d=offset,
                points=np.column_stack(world.to_world(at.astype(float), offset)),
                dashed=bool(covered < 0.75),
                score=float(min(1.0, len(at) / 200)),
            )
        )
    return sorted(lines, key=lambda line: line.d.mean()), stop, crosswalk


def score_lines(lines: list[Line]) -> dict:
    """Against the painted lines as they really are."""
    truth = world.true_lines()
    errors = []
    for line in lines:
        true_d = np.array([world.line_offset(i, line.s + 0.0) for i in range(4)])
        errors.append(np.abs(line.d - true_d).min(0))  # distance to the closest true line
    errors = np.concatenate(errors)
    scored = [line.points for line in lines], [line.score for line in lines]
    return {
        "lines": len(lines),
        "median_cm": float(np.median(errors) * 100),
        "p95_cm": float(np.percentile(errors, 95) * 100),
        **{f"ap@{t}": line_ap(*scored, truth, t) for t in (0.2, 0.5, 1.0)},
    }


def alignment_check(cells: np.ndarray, prior) -> tuple[float, float]:
    """A monitor for localization: how far the paint would have to move to sit on the prior
    map's lines. Returns (sideways shift in metres, yaw in degrees). Paint over 0.6 m from any
    line, such as a moved line, takes no part. Only the sideways part of the shift is reported:
    lane lines say next to nothing about position along the road."""
    target = np.concatenate(prior.lines)
    normals = []
    for line in prior.lines:
        tangent = np.gradient(line, axis=0)
        tangent /= np.linalg.norm(tangent, axis=1)[:, None]
        normals.append(np.column_stack([-tangent[:, 1], tangent[:, 0]]))
    sample = cells[::3]
    shift, yaw = icp_point_to_line(sample, target, np.concatenate(normals))
    heading = world.centre_heading(sample[:, 0].mean())
    lateral = -shift[0] * np.sin(heading) + shift[1] * np.cos(heading)
    return float(abs(lateral)), float(np.degrees(yaw))


# ---- what changed ---------------------------------------------------------------------------


def detect_changes(drive: Drive, paint: list, poses: np.ndarray, prior, size: float = 5.0):
    """Compare the paint with the prior lines, and accumulate the evidence per 5 m of each line
    in log odds. Returns [(line index, s0, s1, mean offset)] where the belief that the
    line moved passes 0.9."""
    prior_d = [float(np.median(world.to_road(*line.T)[1])) for line in prior.lines]
    bins = int((world.STOP_LINE_S - 2) // size)
    belief = np.full((len(prior_d), bins), log_odds(0.02))  # changes are rare
    offsets = [[[] for _ in range(bins)] for _ in prior_d]
    # One observation per 5 scans (10 m of driving), pooled. Neighbouring scans see the same
    # paint from almost the same place: counting each as independent evidence would make the
    # belief far too sure, and one scan alone puts only a point or two on a dash.
    for k in range(0, len(poses), 5):
        seen = accumulate_raw(drive, paint, poses, slice(k, k + 5))
        s, d = world.to_road(*seen.T)
        which = np.floor(s / size).astype(int)
        for i, expected in enumerate(prior_d):
            near = np.abs(d - expected) < 1.4
            for b in np.unique(which[near]):
                offset = d[near & (which == b)] - expected
                if 0 <= b < bins and len(offset) >= 3:
                    moved = float(np.median(offset))
                    belief[i, b] = add_evidence(belief[i, b], abs(moved) > 0.45)
                    if abs(moved) > 0.45:
                        offsets[i][b].append(moved)
    changes = []
    for i in range(len(prior_d)):
        flagged = np.flatnonzero(probability(belief[i]) > 0.9)
        # A dashed line can leave a bin with no paint at all: bridge gaps of one bin.
        for run in np.split(flagged, np.flatnonzero(np.diff(flagged) > 2) + 1):
            if len(run):
                moved = float(np.mean([m for b in run for m in offsets[i][b]]))
                changes.append((i, float(run[0] * size), float((run[-1] + 1) * size), moved))
    return changes


# ---- static objects -------------------------------------------------------------------------


def persistent_points(drive: Drive, seg: Segmented, poses, min_scans: int = 5) -> np.ndarray:
    """(n, 4) x, y, height above the road and brightness of the returns that are not ground and
    stay put: their 0.5 m cell is occupied in several scans. A passing car is not."""
    rows, scan_of = [], []
    for k, (scan, pose) in enumerate(zip(drive.scans, poses, strict=True)):
        keep = ~seg.ground[k]
        p = scan.points[keep]
        normal, offset = seg.planes[k]
        height = p[:, 2] - (offset - p[:, :2] @ normal[:2]) / normal[2]
        rows.append(np.column_stack([to_world(pose, p[:, :2]), height, scan.intensity[keep]]))
        scan_of.append(np.full(keep.sum(), k))
    rows, scan_of = np.concatenate(rows), np.concatenate(scan_of)
    _, cell = np.unique(np.floor(rows[:, :3] / 0.5).astype(int), axis=0, return_inverse=True)
    pairs = np.unique(np.column_stack([cell.ravel(), scan_of]), axis=0)
    scans_per_cell = np.bincount(pairs[:, 0])
    return rows[scans_per_cell[cell.ravel()] >= min_scans]


def find_objects(points: np.ndarray, model) -> list[tuple[np.ndarray, str, float]]:
    """Cluster the persistent points seen from above, and classify each cluster. Returns
    (centre xy, kind, confidence)."""
    points = voxel_downsample(points, 0.2, dims=3)[0]
    labels = dbscan(points[:, :2], 0.9, 8)
    found = []
    for c in range(labels.max() + 1):
        cluster = points[labels == c]
        if len(cluster) < 12:
            continue
        x = features.shape_features(cluster[:, :3], cluster[:, 3])
        proba = model.predict_proba(x[None])[0]
        found.append((cluster[:, :2].mean(0), objects.KINDS[proba.argmax()], float(proba.max())))
    return found


def compare_landmarks(found, prior) -> dict:
    """Match the detected poles and signs to the prior map's."""

    def inside(xy):
        # Only the stretch the drive passed, for both sides of the comparison: beyond it, a
        # map entry can't fairly be called missing, or a detection new.
        return 0 < world.to_road(*xy)[0] < 310

    marks = [(xy, kind) for xy, kind, _ in found if kind in ("pole", "sign") and inside(xy)]
    detected = np.array([xy for xy, _ in marks]).reshape(-1, 2)
    expected = np.array([xy for xy in prior.landmarks if inside(xy)])
    pairs = match(np.linalg.norm(detected[:, None] - expected[None], axis=2), gate=1.5)
    matched_detections, matched_map = {i for i, _ in pairs}, {j for _, j in pairs}

    def where(xy):
        s, d = world.to_road(*xy)
        return round(float(s)), round(float(d))

    return {
        "matched": len(pairs),
        "expected": len(expected),
        "new": [
            (*where(marks[i][0]), marks[i][1])
            for i in range(len(marks))
            if i not in matched_detections
        ],
        "missing": [where(expected[j]) for j in range(len(expected)) if j not in matched_map],
    }


# ---- which lane are we in -------------------------------------------------------------------


def ego_lane(drive: Drive) -> dict:
    """A hidden Markov model over the three lanes. The hidden state is the lane, the observation
    the noisy GPS offset, and lane changes are rare."""
    centres = np.array(world.LANE_CENTRES)
    measured = world.to_road(*drive.gps.T)[1]
    truth = np.abs(world.to_road(*drive.poses[:, :2].T)[1][:, None] - centres).argmin(1)
    emission = -0.5 * ((measured[:, None] - centres) / 1.2) ** 2
    change = 0.01
    transition = np.array(
        [
            [1 - change, change, 1e-9],
            [change / 2, 1 - change, change / 2],
            [1e-9, change, 1 - change],
        ]
    )
    out = {}
    for name, path in (
        ("nearest lane", emission.argmax(1)),
        ("Viterbi", viterbi(emission, np.log(transition))),
    ):
        out[name] = {
            "accuracy": float((path == truth).mean()),
            "switches": int((np.diff(path) != 0).sum()),
        }
    return out


# ---- the whole drive ------------------------------------------------------------------------


def run(seed: int = 0) -> dict:
    drive, prior = simulate(seed), world.prior_map()
    truth_ground = [scan.truth != OBJECT for scan in drive.scans]
    report = {}

    segmented = {method: segment(drive, method, seed) for method in ("fixed", "otsu", "gmm")}
    seg = segmented["gmm"]
    report["ground"] = mask_score(seg.ground, truth_ground)
    report["paint"] = {
        method: mask_score(s.paint, [scan.truth == PAINT for scan in drive.scans])
        for method, s in segmented.items()
    }

    detections = [pole_candidates(scan, g) for scan, g in zip(drive.scans, seg.ground, strict=True)]
    reckoned = dead_reckoning(drive)
    without, _ = localize(drive, prior, detections, landmarks=False)
    online, used = localize(drive, prior, detections)
    offline = optimize(online, drive.odometry, DT, drive.gps, used)
    gps_poses = np.column_stack([drive.gps, drive.poses[:, 2]])
    report["localization"] = {
        "odometry only": pose_error(reckoned, drive.poses),
        "GPS only": pose_error(gps_poses, drive.poses) | {"heading_deg": None},
        "EKF: odometry + GPS": pose_error(without, drive.poses),
        "EKF: + mapped landmarks": pose_error(online, drive.poses),
        "pose graph (offline)": pose_error(offline, drive.poses),
    }

    report["maps"], report["alignment"] = {}, {}
    for name, poses in (
        ("odometry + GPS", without),
        ("+ landmarks", online),
        ("pose graph", offline),
        ("true poses", drive.poses),
    ):
        cells = accumulate(drive, seg.paint, poses)
        lines, stop, crosswalk = find_lines(cells, seed)
        report["maps"][name] = score_lines(lines)
        report["alignment"][name] = alignment_check(cells, prior)
        if name == "+ landmarks":
            report["markings"] = {
                "lines": [(round(float(line.d.mean()), 1), line.dashed) for line in lines],
                "stop_line": stop,
                "crosswalk": crosswalk,
            }

    report["changes"] = detect_changes(drive, seg.paint, online, prior)

    x, y, _ = features.dataset(500, 4, seed=seed + 100)
    model = GradientBoosting().fit(x, y)
    points = persistent_points(drive, seg, online)
    found = find_objects(points, model)
    report["objects"] = {kind: sum(k == kind for _, k, _ in found) for kind in objects.KINDS}
    report["landmarks"] = compare_landmarks(found, prior)
    report["ego_lane"] = ego_lane(drive)
    report["returns"] = {
        "scans": len(drive.scans),
        "points": int(sum(len(scan.points) for scan in drive.scans)),
        "paint": int(sum((scan.truth == PAINT).sum() for scan in drive.scans)),
        "ground": int(sum((scan.truth == GROUND).sum() for scan in drive.scans)),
    }
    return report
