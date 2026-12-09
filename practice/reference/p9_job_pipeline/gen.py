"""Random operation sequences for p9_job_pipeline (see reference/AUTHORING.md)."""

from __future__ import annotations

import random

NAMES = ["build", "test", "lint", "pack", "ship"]


def _name_list(rng: random.Random) -> str:
    names = [rng.choice(NAMES) for _ in range(rng.choice([0, 1, 1, 2, 2, 3]))]
    return "[" + ", ".join(f'"{name}"' for name in names) + "]"


def generate(level: int, rng: random.Random, n: int) -> list[str]:
    """Return n DSL call lines (no arrows) using only methods of levels <= level."""
    weights = {"add_stage": 2, "jobs_completed": 5, "total_time": 2}
    if level >= 2:
        weights |= {"set_workers": 4, "slowest_stages": 2}
    if level >= 3:
        weights |= {"add_mixed_stage": 2, "add_job": 4}
    if level >= 4:
        weights |= {"set_dependencies": 5, "critical_path": 3}
    ops, op_weights = list(weights), list(weights.values())

    out: list[str] = []
    ts = 0
    for _ in range(n):
        ts += rng.randint(1, 3)
        op = rng.choices(ops, op_weights)[0]
        name = rng.choice(NAMES)
        if op == "add_stage":
            jobs = rng.choice([-1, 0, 1, 2, 3, 5, 7, 9, 12])
            out.append(f'add_stage({ts}, "{name}", {jobs}, {rng.choice([0, 1, 2, 3, 4, 5, 6])})')
        elif op == "jobs_completed":
            out.append(f"jobs_completed({ts}, {rng.randint(0, rng.choice([10, 40, 120]))})")
        elif op in ("total_time", "critical_path"):
            out.append(f"{op}({ts})")
        elif op == "set_workers":
            out.append(f'set_workers({ts}, "{name}", {rng.choice([0, 1, 1, 2, 2, 3, 4, 20])})')
        elif op == "slowest_stages":
            out.append(f"slowest_stages({ts}, {rng.randint(1, 5)})")
        elif op == "add_mixed_stage":
            durations = [rng.randint(1, 9) for _ in range(rng.randint(0, 5))]
            if rng.random() < 0.08:
                durations.append(0)
            out.append(f'add_mixed_stage({ts}, "{name}", {durations})')
        elif op == "add_job":
            out.append(f'add_job({ts}, "{name}", {rng.choice([0, 1, 2, 3, 5, 8, 13])})')
        elif op == "set_dependencies":
            out.append(f'set_dependencies({ts}, "{name}", {_name_list(rng)})')
    return out
