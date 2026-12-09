"""Random operation sequences for p8_rule_chain (see reference/AUTHORING.md)."""

from __future__ import annotations

import random

NAMES = ["a", "b", "c", "d", "e"]
# "x" is never added, so references to it stay missing.
TARGETS = [*NAMES, "x", "pass", "pass", "pass", "pass", "fail", "fail"]


def generate(level: int, rng: random.Random, n: int) -> list[str]:
    """Return n DSL call lines (no arrows) using only methods of levels <= level."""
    weights = {"add_rule": 5, "set_result": 4, "resolve": 6}
    if level >= 2:
        weights |= {"delete_rule": 3, "is_valid": 2, "is_eligible": 2, "loop_rules": 2}
    if level >= 3:
        weights |= {"add_group": 4}
    if level >= 4:
        weights |= {"dependents": 4, "resolve_at": 6}
    ops, op_weights = list(weights), list(weights.values())

    out: list[str] = []
    ts = 0
    for _ in range(n):
        ts += rng.randint(1, 3)
        op = rng.choices(ops, op_weights)[0]
        name = rng.choice(NAMES) if rng.random() < 0.95 else rng.choice(["x", "pass", "fail"])
        if op in ("add_rule", "set_result"):
            out.append(f'{op}({ts}, "{name}", "{rng.choice(TARGETS)}")')
        elif op in ("resolve", "delete_rule", "dependents"):
            out.append(f'{op}({ts}, "{name}")')
        elif op in ("is_valid", "is_eligible", "loop_rules"):
            out.append(f"{op}({ts})")
        elif op == "add_group":
            mode = rng.choice(["all", "all", "any", "any", "one"])
            members = [
                rng.choice([*NAMES, *NAMES, "x"]) for _ in range(rng.choice([0, 1, 2, 2, 3]))
            ]
            if rng.random() < 0.05:
                members.append("pass")
            quoted = ", ".join(f'"{m}"' for m in members)
            out.append(f'add_group({ts}, "{name}", "{mode}", [{quoted}])')
        elif op == "resolve_at":
            out.append(f'resolve_at({ts}, "{name}", {rng.randint(max(0, ts - 60), ts)})')
    return out
