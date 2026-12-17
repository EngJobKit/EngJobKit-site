"""How good is it? Classification metrics, calibration, honest splits, and distances between
map lines."""

from __future__ import annotations

import math

import numpy as np


def confusion(y, predicted, k: int) -> np.ndarray:
    """table[true][predicted]."""
    table = np.zeros((k, k), dtype=int)
    np.add.at(table, (y, predicted), 1)
    return table


def macro_f1(y, predicted, k: int) -> float:
    """F1 = 2 TP / (2 TP + FP + FN) per class, averaged, so a rare class counts as much as a
    common one."""
    table = confusion(y, predicted, k)
    tp = np.diag(table)
    denominator = table.sum(0) + table.sum(1)
    return float(np.mean(2 * tp / np.maximum(denominator, 1)))


def precision_recall_curve(score, positive):
    """Precision and recall at every distinct threshold, from the strictest down."""
    order = np.argsort(-score, kind="stable")
    score, positive = score[order], positive[order]
    last = np.append(score[1:] != score[:-1], True)  # ties share one point
    tp = np.cumsum(positive)[last]
    predicted = np.flatnonzero(last) + 1
    return tp / predicted, tp / positive.sum()


def average_precision(score, positive) -> float:
    """The area under the precision-recall curve, as a step function."""
    precision, recall = precision_recall_curve(score, positive)
    return float(np.sum(np.diff(recall, prepend=0.0) * precision))


def roc_auc(score, positive) -> float:
    """The chance a random positive outscores a random negative (the Mann-Whitney statistic)."""
    pos, neg = score[positive], score[~positive]
    wins = (pos[:, None] > neg[None, :]).sum() + 0.5 * (pos[:, None] == neg[None, :]).sum()
    return float(wins / (len(pos) * len(neg)))


def log_loss(proba, y) -> float:
    return float(-np.log(np.clip(proba[np.arange(len(y)), y], 1e-12, 1)).mean())


def expected_calibration_error(proba, y, bins: int = 10) -> float:
    """Of the predictions made with 80% confidence, are 80% right? Group by confidence and
    average the gap between confidence and accuracy."""
    confidence, correct = proba.max(1), proba.argmax(1) == y
    bin_index = np.minimum((confidence * bins).astype(int), bins - 1)
    error = 0.0
    for b in range(bins):
        inside = bin_index == b
        if inside.any():
            error += inside.mean() * abs(confidence[inside].mean() - correct[inside].mean())
    return float(error)


def temperature_scale(proba, temperature: float) -> np.ndarray:
    """Soften (T > 1) or sharpen (T < 1) probabilities. The predicted class never changes."""
    logits = np.log(np.clip(proba, 1e-6, 1)) / temperature
    logits -= logits.max(1, keepdims=True)
    e = np.exp(logits)
    return e / e.sum(1, keepdims=True)


def fit_temperature(proba, y) -> float:
    """The one parameter that minimizes log loss on a validation set."""
    grid = np.exp(np.linspace(np.log(0.2), np.log(5.0), 121))
    return float(min(grid, key=lambda t: log_loss(temperature_scale(proba, t), y)))


def group_split(group, test_fraction: float, rng) -> tuple[np.ndarray, np.ndarray]:
    """(train mask, test mask) that keeps all rows of a group together. Groups are whatever
    makes rows alike: an object, a drive, a road segment, a day."""
    names = rng.permutation(np.unique(group))
    test = np.isin(group, names[: int(round(test_fraction * len(names)))])
    return ~test, test


def bootstrap_interval(correct, group, rng, rounds: int = 2000):
    """A 95% interval for accuracy, resampling whole groups: rows of one group are not
    independent, and resampling rows would make the interval too narrow."""
    names, index = np.unique(group, return_inverse=True)
    hits = np.bincount(index, weights=correct)
    sizes = np.bincount(index)
    picks = rng.integers(0, len(names), (rounds, len(names)))
    accuracy = hits[picks].sum(1) / sizes[picks].sum(1)
    return tuple(np.quantile(accuracy, [0.025, 0.975]))


def permutation_importance(model, x, y, rng, repeats: int = 5) -> np.ndarray:
    """How much accuracy drops when one feature is shuffled. Works for any model; correlated
    features share the blame and each looks less important than it is."""
    base = (model.predict(x) == y).mean()
    drops = np.zeros(x.shape[1])
    for f in range(x.shape[1]):
        for _ in range(repeats):
            shuffled = x.copy()
            shuffled[:, f] = rng.permutation(shuffled[:, f])
            drops[f] += base - (model.predict(shuffled) == y).mean()
    return drops / repeats


def _distances(a, b):
    return np.sqrt(((a[:, None] - b[None]) ** 2).sum(2))


def chamfer(a: np.ndarray, b: np.ndarray) -> float:
    """The mean distance from each point of one set to the nearest of the other, both ways.
    Order doesn't matter, so a line that zigzags between the right places still scores well."""
    d = _distances(a, b)
    return float((d.min(1).mean() + d.min(0).mean()) / 2)


def frechet(a: np.ndarray, b: np.ndarray) -> float:
    """The discrete Frechet distance: the shortest leash that lets two walkers each follow their
    line forwards. It respects order and shows the worst error, which Chamfer averages away."""
    d = _distances(a, b)
    reach = np.empty_like(d)
    for i in range(len(a)):
        for j in range(len(b)):
            if i == 0 and j == 0:
                before = 0.0
            elif i == 0:
                before = reach[0, j - 1]
            elif j == 0:
                before = reach[i - 1, 0]
            else:
                before = min(reach[i - 1, j], reach[i - 1, j - 1], reach[i, j - 1])
            reach[i, j] = max(before, d[i, j])
    return float(reach[-1, -1])


def line_hits(lines, scores, truth, threshold: float):
    """Which predictions are hits: going from the most confident down, each is a hit if it is
    within `threshold` metres (Chamfer) of a true line nobody has claimed. Returns the scores
    and a 0/1 array in the same order."""
    order = np.argsort(-np.asarray(scores), kind="stable")
    free = set(range(len(truth)))
    hit = []
    for i in order:
        best = min(free, key=lambda j: chamfer(lines[i], truth[j]), default=None)
        if best is not None and chamfer(lines[i], truth[best]) < threshold:
            free.remove(best)
            hit.append(1.0)
        else:
            hit.append(0.0)
    return np.asarray(scores, dtype=float)[order], np.array(hit)


def _average_precision_of_hits(score, hit, positives: int) -> float:
    order = np.argsort(-score, kind="stable")
    hit = hit[order]
    precision = np.cumsum(hit) / np.arange(1, len(hit) + 1)
    return float((precision * hit).sum() / max(positives, 1))


def line_ap(lines, scores, truth, threshold: float) -> float:
    """Average precision for the map lines of one scene, as vectorized-map benchmarks define it."""
    score, hit = line_hits(lines, scores, truth, threshold)
    return _average_precision_of_hits(score, hit, len(truth))


def pooled_line_ap(scenes, threshold: float) -> float:
    """Average precision over many scenes, each given as (lines, scores, truth). Hits are decided
    within a scene (a prediction can only claim one of its own scene's lines) but ranked across all
    of them, so a confident wrong line in one scene hurts the right lines in every other."""
    scores, hits, positives = [], [], 0
    for lines, line_scores, truth in scenes:
        s, h = line_hits(lines, line_scores, truth, threshold)
        scores.append(s)
        hits.append(h)
        positives += len(truth)
    if not scores:
        return 0.0
    return _average_precision_of_hits(np.concatenate(scores), np.concatenate(hits), positives)


def _erf(z):
    return np.vectorize(math.erf)(z)


def gaussian_crps(mean, std, truth) -> np.ndarray:
    """The continuous ranked probability score of a Gaussian forecast, in closed form. It is
    the integral of (forecast CDF - step at the truth)^2: a score for a whole distribution,
    in the units of the quantity, that is lowest when the forecast is both sharp and right."""
    std = np.maximum(std, 1e-9)
    z = (truth - mean) / std
    cdf = 0.5 * (1 + _erf(z / math.sqrt(2)))
    pdf = np.exp(-0.5 * z**2) / math.sqrt(2 * math.pi)
    return std * (z * (2 * cdf - 1) + 2 * pdf - 1 / math.sqrt(math.pi))


def sample_crps(samples, truth) -> np.ndarray:
    """CRPS estimated from samples (axis 1): E|X - y| - E|X - X'| / 2, with the pairs of distinct
    samples only (a sample's distance to itself would shrink the spread). It works for any
    forecast you can draw from, which is why it can compare a diffusion model with a GP."""
    count = samples.shape[1]
    spread = np.abs(samples[:, :, None] - samples[:, None, :]).sum((1, 2)) / (count * (count - 1))
    return np.abs(samples - truth[:, None]).mean(1) - spread / 2


def interval_coverage(low, high, truth) -> float:
    """The share of true values inside [low, high]. For a 90% interval it should be 0.9."""
    return float(np.mean((truth >= low) & (truth <= high)))
