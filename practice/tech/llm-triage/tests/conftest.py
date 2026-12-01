"""Shared fixtures. `built` runs the whole pipeline once, on a small dataset, for every test
that only reads; tests that change data make their own with `fresh`."""

from __future__ import annotations

import dataclasses
import json
from pathlib import Path

import pytest
from anthropic.types.beta import BetaMessage, BetaTextBlock, BetaToolUseBlock, BetaUsage

from triage import config, detect, enrich, features, generate, pipeline


def settings_in(folder: Path) -> config.Settings:
    return dataclasses.replace(config.load(), data_dir=folder)


@pytest.fixture(scope="session")
def built(tmp_path_factory) -> config.Settings:
    settings = settings_in(tmp_path_factory.mktemp("built"))
    generate.generate(settings, accounts=1500, days=21, seed=7)
    pipeline.ingest(settings)
    enrich.label_user_agents(settings, enrich.RuleLabeler())
    features.build(settings)
    detect.train(settings)
    detect.score(settings)
    return settings


@pytest.fixture
def fresh(tmp_path) -> config.Settings:
    """An empty data folder."""
    return settings_in(tmp_path)


def write_raw(settings: config.Settings, name: str, rows: list[dict]) -> Path:
    """A raw file the way producers deliver them: one JSON object per line."""
    settings.raw_dir.mkdir(parents=True, exist_ok=True)
    path = settings.raw_dir / name
    path.write_text("".join(json.dumps(r, default=str) + "\n" for r in rows), encoding="utf-8")
    return path


def event(event_id: str, ts: str, event_type: str = "login_success", **fields) -> dict:
    """One telemetry event with ordinary defaults: a laptop at home in one city."""
    return {
        "event_id": event_id, "ts": ts,
        "account_id": "acct_000001", "event_type": event_type, "ip": "100.64.0.1",
        "asn": 64600, "asn_name": "Home Broadband", "asn_type": "residential",
        "country": "US", "city": "Chicago", "lat": 41.88, "lon": -87.63,
        "device_id": "dev_laptop", "user_agent": "Mozilla/5.0 (Windows NT 10.0) Chrome/130.0",
    } | fields


# A scripted model: plays back fixed responses and records every request -------------------

def tool_use(*calls: tuple[str, dict]) -> BetaMessage:
    blocks = [BetaToolUseBlock(type="tool_use", id=f"toolu_{i}", name=name, input=args)
              for i, (name, args) in enumerate(calls)]
    return _message(blocks, "tool_use")


def final_text(text: str, stop_reason: str = "end_turn") -> BetaMessage:
    return _message([BetaTextBlock(type="text", text=text)], stop_reason)


def _message(content: list, stop_reason: str) -> BetaMessage:
    return BetaMessage(id="msg_test", type="message", role="assistant", model="scripted",
                       content=content, stop_reason=stop_reason, stop_sequence=None,
                       usage=BetaUsage(input_tokens=100, output_tokens=20,
                                       cache_read_input_tokens=50))


class ScriptedModel:
    name = "scripted"

    def __init__(self, *responses: BetaMessage, repeat_last: bool = False):
        self.responses = list(responses)
        self.repeat_last = repeat_last
        self.requests: list[dict] = []

    def create(self, **params) -> BetaMessage:
        # Copy the message list: the agent keeps appending to the one it passed.
        self.requests.append({**params, "messages": list(params["messages"])})
        if self.repeat_last and len(self.responses) == 1:
            return self.responses[0]
        return self.responses.pop(0)
