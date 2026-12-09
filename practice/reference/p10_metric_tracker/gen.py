"""Random operation sequences for p10_metric_tracker (see reference/AUTHORING.md)."""

from __future__ import annotations

import random

METRICS = ["api", "db", "web", "auth"]
IDS = [f"e{i}" for i in range(1, 13)]


def generate(level: int, rng: random.Random, n: int) -> list[str]:
    """Return n DSL call lines (no arrows) using only methods of levels <= level."""
    weights = {"record": 8, "count": 4, "average": 4}
    if level >= 2:
        weights |= {"minimum": 3, "maximum": 3, "top_metrics": 3}
    if level >= 3:
        weights |= {"percentile": 5, "record_at": 6}
    if level >= 4:
        weights |= {"set_retention": 3, "record_unique": 5}
    ops, op_weights = list(weights), list(weights.values())

    out: list[str] = []
    ts = 0
    for _ in range(n):
        ts += rng.randint(1, 4)
        op = rng.choices(ops, op_weights)[0]
        metric = rng.choice(METRICS)
        window = rng.choice([1, 2, 5, 10, 20, 40, 100, 1000])
        if op == "record":
            out.append(f'record({ts}, "{metric}", {rng.randint(0, 60)})')
        elif op in ("count", "average", "minimum", "maximum"):
            out.append(f'{op}({ts}, "{metric}", {window})')
        elif op == "top_metrics":
            out.append(f"top_metrics({ts}, {rng.randint(1, 5)}, {window})")
        elif op == "percentile":
            p = rng.choice([0, 1, 25, 33, 34, 50, 51, 75, 90, 99, 100, 101])
            out.append(f'percentile({ts}, "{metric}", {window}, {p})')
        elif op == "record_at":
            event_time = max(0, ts + rng.randint(-40, 2))
            out.append(f'record_at({ts}, "{metric}", {event_time}, {rng.randint(0, 60)})')
        elif op == "set_retention":
            out.append(f'set_retention({ts}, "{metric}", {rng.choice([0, 5, 10, 25, 60, 500])})')
        elif op == "record_unique":
            out.append(
                f'record_unique({ts}, "{rng.choice(IDS)}", "{metric}", {rng.randint(0, 60)})'
            )
    return out
