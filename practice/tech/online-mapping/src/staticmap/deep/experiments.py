"""The runs behind the numbers on the page: `staticmap vectormap` and `staticmap generate`."""

from __future__ import annotations

import time

import numpy as np
import torch

from .. import baseline, roadahead, scenes
from . import deploy, generative, vectormap

CONDITIONS = {
    "clean": {"wear": 0.0, "vehicles": 0, "prior": "accurate"},
    "worn paint, trucks": {"wear": 0.5, "vehicles": 2, "prior": "accurate"},
    "stale prior": {"wear": 0.0, "vehicles": 0, "prior": "stale"},
    "worn + stale": {"wear": 0.5, "vehicles": 2, "prior": "stale"},
}


def vectormap_comparison(
    seed: int = 0, steps: int = 1200, train_scenes: int = 3000, tests: int = 300
):
    """Train three vector-map models and score them, with the classical pipeline and a copy of
    the prior, under four conditions. Returns (table rows, details)."""
    rng = np.random.default_rng(seed)
    items = [scenes.make_scene(rng) for _ in range(train_scenes)]
    mixed = vectormap.Data.of(items)
    # The same scenes, but the prior is always the accurate one: what a training set that never
    # saw the map go out of date looks like.
    optimistic = vectormap.Data.of([scenes.with_prior(s, "accurate", rng) for s in items])
    test_rng = np.random.default_rng(seed + 1000)
    tests_by_condition = {
        name: [scenes.make_scene(test_rng, keep_points=True, **kwargs) for _ in range(tests)]
        for name, kwargs in CONDITIONS.items()
    }

    models, seconds = {}, {}
    for name, data, use_prior in [
        ("LiDAR only", mixed, False),
        ("LiDAR + prior", mixed, True),
        ("LiDAR + prior, good priors only", optimistic, True),
    ]:
        model = vectormap.make_model(use_prior, seed)
        start = time.time()
        vectormap.train(model, data, steps, seed)
        seconds[name] = time.time() - start
        models[name] = model

    groups = list(tests_by_condition.values())
    predictions = {
        "Classical pipeline": [
            [baseline.find_lines(s, np.random.default_rng(i))[:2] for i, s in enumerate(group)]
            for group in groups
        ],
        "Copy the prior map": [
            [(s.prior_lines, np.ones(len(s.prior_lines))) for s in group] for group in groups
        ],
    }
    for name, model in models.items():
        predictions[name] = [
            [p[:2] for p in vectormap.predict(model, vectormap.Data.of(group))] for group in groups
        ]
    # Averaged over the three thresholds, and at the strictest alone, which is the one a lane
    # line that is a metre off the truth fails.
    rows = {
        name: {
            "mean": [
                vectormap.average_precision(p, g)
                for p, g in zip(per_condition, groups, strict=True)
            ],
            "strict": [
                vectormap.average_precision(p, g, thresholds=(0.5,))
                for p, g in zip(per_condition, groups, strict=True)
            ],
        }
        for name, per_condition in predictions.items()
    }
    return rows, {"seconds": seconds, "models": models}


def deployment(model: vectormap.VectorMapNet) -> dict[str, float]:
    bev = torch.randn(1, 3, scenes.ROWS, scenes.COLS)
    prior = torch.rand(1, 1, scenes.ROWS, scenes.COLS)
    return deploy.report(model, bev, prior)


def road_ahead(seed: int = 0, steps: int = 12000, train_layouts: int = 50000, tests: int = 500):
    """Score a polynomial, a Gaussian process, a diffusion model and a flow-matching model on
    completing the road, on roads like the training roads and on roads with 2.5x the curvature.
    Returns a list of (name, {condition: scores})."""
    seen, ahead = roadahead.SEEN, roadahead.AHEAD
    train = roadahead.dataset(train_layouts, seed + 1)
    validation = roadahead.dataset(500, seed + 2)
    sets = {
        "like training": roadahead.dataset(tests, seed + 3),
        "2.5x sharper curves": roadahead.dataset(tests, seed + 4, sharpness=2.5),
    }

    results = []
    # The polynomial gets an uncertainty the only honest way a point forecast can: the spread of
    # its own errors on data it wasn't fitted to.
    sigma = (validation[:, :, ahead] - roadahead.polynomial(validation[:, :, seen])).std(0)
    results.append(
        (
            "Polynomial + error spread",
            {
                name: roadahead.score_gaussian(
                    roadahead.polynomial(d[:, :, seen]),
                    np.broadcast_to(sigma, d[:, :, ahead].shape),
                    d[:, :, ahead],
                )
                for name, d in sets.items()
            },
        )
    )
    length, signal = roadahead.tune_gaussian_process(
        validation[:200, :, seen], validation[:200, :, ahead]
    )
    results.append(
        (
            "Gaussian process",
            {
                name: roadahead.score_gaussian(
                    *roadahead.gaussian_process(d[:, :, seen], length, signal), d[:, :, ahead]
                )
                for name, d in sets.items()
            },
        )
    )
    timings = {}
    for kind, sampler, counts in [
        ("diffusion", generative.sample_ddim, (5, 20, 100)),
        ("flow", generative.sample_flow, (1, 4, 16, 64)),
    ]:
        start = time.time()
        net = generative.train(kind, train[:, :, seen], train[:, :, ahead], steps, seed)
        timings[kind] = time.time() - start
        label = "Diffusion (DDIM)" if kind == "diffusion" else "Flow matching (Euler)"
        for count in counts:
            results.append(
                (
                    f"{label}, {count} step{'s' if count > 1 else ''}",
                    {
                        name: generative.score(
                            sampler(net, d[:, :, seen], 64, count, seed), d[:, :, ahead]
                        )
                        for name, d in sets.items()
                    },
                )
            )
    return results, timings
