"""The command line, against the built dataset: each command prints what a person needs."""

from __future__ import annotations

import pytest

from triage import cli


@pytest.fixture
def run(built, monkeypatch, capsys):
    monkeypatch.setenv("TRIAGE_DATA_DIR", str(built.data_dir))

    def go(*argv: str) -> str:
        cli.main(list(argv))
        return capsys.readouterr().out

    return go


def test_alerts_and_investigate(run):
    first = run("alerts", "--limit", "3").splitlines()
    assert len(first) == 3
    alert_id = first[0].split()[0]
    out = run("investigate", alert_id)
    assert out.startswith(f"Alert {alert_id}: ")
    assert "stopped: verdict" in out


def test_ask_offline_shows_passages(run):
    out = run("ask", "How long are payouts held after a takeover?")
    assert "[account-takeover#containment]" in out


def test_eval_retrieval_table(run):
    out = run("eval", "retrieval")
    assert "hybrid" in out and "recall@5" in out


def test_pipeline_with_nothing_new_rebuilds_nothing(run):
    out = run("pipeline")
    assert "ingest: no new raw files" in out and "features: up to date" in out
