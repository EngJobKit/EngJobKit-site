"""What a model costs to run, and whether the thing you ship is the thing you trained.

Accuracy is one number about a model; the others a vehicle cares about are how long one forward
pass takes (and how long the slowest ones take), how much arithmetic it is, and whether the
exported graph gives the same answer as the training code."""

from __future__ import annotations

import time

import numpy as np
import torch
from torch.utils.flop_counter import FlopCounterMode


def parameters(model) -> int:
    return sum(p.numel() for p in model.parameters())


def flops(model, *inputs) -> int:
    """Multiply-adds count as two operations, as is conventional."""
    with FlopCounterMode(
        display=False
    ) as counter:  # not under no_grad: its module hooks need grads
        model(*inputs)
    return counter.get_total_flops()


def latency(run, runs: int = 100, warmup: int = 10) -> tuple[float, float]:
    """(median, 99th percentile) of one call, in milliseconds, on one thread.

    The median is what the average frame costs. The 99th percentile is what the unluckiest
    frame costs, and a real-time system has to be sized for that one: a deadline missed once in
    a hundred frames is missed several times a minute."""
    times = []
    with torch.no_grad():
        for i in range(warmup + runs):
            start = time.perf_counter()
            run()
            if i >= warmup:
                times.append((time.perf_counter() - start) * 1000)
    return float(np.median(times)), float(np.percentile(times, 99))


def export_matches(model, *inputs) -> tuple[object, float]:
    """Export the model to a standalone graph, with no Python class behind it (what a C++
    runtime loads), and return it with the largest difference from the original's outputs.
    The two should agree to rounding error; if they don't, the export changed the model."""
    model.eval()
    with torch.no_grad():
        graph = torch.export.export(model, tuple(inputs)).module()
        before, after = model(*inputs), graph(*inputs)
    worst = max(float((a - b).abs().max()) for a, b in zip(before, after, strict=True))
    return graph, worst


def report(model, bev: torch.Tensor, prior: torch.Tensor) -> dict[str, float]:
    """One scene at a time (batch 1), on one CPU thread."""
    threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        model.eval()
        graph, worst = export_matches(model, bev, prior)
        eager = latency(lambda: model(bev, prior))
        exported = latency(lambda: graph(bev, prior))
    finally:
        torch.set_num_threads(threads)
    return {
        "parameters": parameters(model),
        "megaflops": flops(model, bev, prior) / 1e6,
        "eager_median_ms": eager[0],
        "eager_p99_ms": eager[1],
        "exported_median_ms": exported[0],
        "exported_p99_ms": exported[1],
        "export_difference": worst,
    }
