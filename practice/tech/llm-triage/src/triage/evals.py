"""Evals: numbers that say whether a change made the system better or worse.

An LLM system has no compiler and few exceptions: a worse prompt still runs, and the output
still reads well. Evals are the tests that catch it. Each eval here is a fixed set of cases
with known answers and a scoring rule, and both run offline in seconds, so they can run on
every change:

- Retrieval: for each question, which runbook sections hold the answer. Scores recall@k (was a
  right section in the top k?) and MRR (how high was the first one?), per retriever.
- Agent: alerts whose truth the generator recorded. Scores the verdicts the way the team
  would: a missed attack is the worst outcome, a false alarm costs a customer, and an
  escalation costs an analyst's time. Plus turns, tool calls, tokens and dollars per alert.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from . import db, rag
from .agent import investigate
from .config import Settings
from .llm import Model, Usage
from .tools import Investigator


@dataclass
class RetrievalScores:
    mode: str
    recall_at_1: float
    recall_at_5: float
    mrr: float
    misses: list[str] = field(default_factory=list)  # questions with nothing relevant in the top 5


def load_cases(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def retrieval(index: rag.Index, cases: list[dict]) -> list[RetrievalScores]:
    out = []
    for mode in ("bm25", "vector", "hybrid"):
        hits1 = hits5 = 0
        reciprocal = 0.0
        misses = []
        for case in cases:
            ranked = [h.chunk.section_id for h in index.search(case["question"], 10, mode)]
            first = next((i for i, s in enumerate(ranked, 1) if s in case["relevant"]), None)
            hits1 += first == 1
            hits5 += first is not None and first <= 5
            reciprocal += 1 / first if first else 0
            if first is None or first > 5:
                misses.append(case["question"])
        n = len(cases)
        out.append(RetrievalScores(mode, hits1 / n, hits5 / n, reciprocal / n, misses))
    return out


@dataclass
class AgentScores:
    model: str
    alerts: int
    attacks: int
    caught: int  # attacks called malicious
    missed: int  # attacks called benign: the worst outcome
    false_alarms: int  # honest activity called malicious
    cleared: int  # honest activity called benign
    escalated: int  # needs_human, either way
    ungrounded: int  # verdicts that cited ids no tool returned
    turns: float
    tool_calls: float
    seconds: float
    usage: Usage
    cost: float | None
    rows: list[dict] = field(default_factory=list)


def labelled_alerts(settings: Settings) -> list[dict]:
    """Each alert with its truth: malicious if any of its events belongs to an attack."""
    return db.rows(db.connect(settings), """
        SELECT a.alert_id, bool_or(coalesce(l.malicious, false)) AS malicious,
               any_value(i.kind) AS kind
        FROM alerts a, unnest(a.event_ids) AS u(event_id)
        LEFT JOIN labels l ON l.event_id = u.event_id
        LEFT JOIN incidents i ON i.incident_id = l.incident_id
        GROUP BY a.alert_id ORDER BY a.alert_id
    """)


def agent(settings: Settings, model: Model, limit: int | None = None,
          investigator: Investigator | None = None) -> AgentScores:
    cases = labelled_alerts(settings)
    if limit is not None:  # every attack, then honest alerts up to the limit
        attacks = [c for c in cases if c["malicious"]]
        cases = attacks + [c for c in cases if not c["malicious"]][:max(0, limit - len(attacks))]
    investigator = investigator or Investigator(settings)
    usage = Usage()
    rows = []
    for case in cases:
        run = investigate(case["alert_id"], model, investigator, traces=settings.traces_dir)
        for name in ("input_tokens", "output_tokens", "cache_read_tokens",
                     "cache_write_tokens", "calls"):
            setattr(usage, name, getattr(usage, name) + getattr(run.usage, name))
        rows.append({**case, "disposition": run.verdict.disposition, "turns": run.turns,
                     "tool_calls": len(run.tool_calls), "seconds": run.seconds,
                     "grounded": not run.grounding_problems, "stopped": run.stopped})
    n = len(rows) or 1

    def count(malicious: bool, disposition: str) -> int:
        return sum(r["malicious"] == malicious and r["disposition"] == disposition for r in rows)

    return AgentScores(
        model=model.name, alerts=len(rows), attacks=sum(r["malicious"] for r in rows),
        caught=count(True, "malicious"), missed=count(True, "benign"),
        false_alarms=count(False, "malicious"), cleared=count(False, "benign"),
        escalated=sum(r["disposition"] == "needs_human" for r in rows),
        ungrounded=sum(not r["grounded"] for r in rows),
        turns=sum(r["turns"] for r in rows) / n,
        tool_calls=sum(r["tool_calls"] for r in rows) / n,
        seconds=sum(r["seconds"] for r in rows) / n,
        usage=usage, cost=usage.cost(model.name), rows=rows,
    )
