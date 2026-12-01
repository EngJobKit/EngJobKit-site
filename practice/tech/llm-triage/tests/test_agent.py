"""The agent loop, driven by a scripted model: what it sends back, how it stops, and how it
fails safe. Then the offline model end to end, and the human review step."""

from __future__ import annotations

import json

import pytest
from conftest import ScriptedModel, final_text, tool_use

from triage import db, evals, rag
from triage.agent import Investigation, Verdict, investigate, review
from triage.generate import INJECTION_UA
from triage.offline import OfflineModel
from triage.tools import Investigator


@pytest.fixture(scope="module")
def investigator(built) -> Investigator:
    return Investigator(built, rag.Index.load(built.knowledge_dir))


@pytest.fixture(scope="module")
def alert(built) -> dict:
    return db.rows(db.connect(built), "SELECT * FROM alerts ORDER BY score DESC LIMIT 1")[0]


def verdict(**changes) -> str:
    return json.dumps({
        "disposition": "malicious", "confidence": "high", "pattern": "account_takeover",
        "summary": "test", "evidence_event_ids": [], "runbook_chunk_ids": [],
        "recommended_actions": ["lock_account"],
    } | changes)


def test_tool_definitions_are_strict(investigator):
    definitions = {t.name: t.claude_definition() for t in investigator.tools()}
    assert set(definitions) == {"get_alert", "account_profile", "account_timeline",
                                "ip_activity", "search_runbooks"}
    for d in definitions.values():
        assert d["strict"] is True
        assert d["input_schema"]["additionalProperties"] is False
        assert len(d["description"]) > 80  # the description is the model's documentation


def test_parallel_calls_get_one_results_message(alert, investigator):
    model = ScriptedModel(
        tool_use(("get_alert", {"alert_id": alert["alert_id"]}),
                 ("search_runbooks", {"query": "account takeover", "k": 2})),
        final_text(verdict(evidence_event_ids=[alert["trigger_event_id"]])),
    )
    run = investigate(alert["alert_id"], model, investigator)
    sent = model.requests[1]["messages"]
    assert [m["role"] for m in sent] == ["user", "assistant", "user"]
    results = sent[-1]["content"]
    assert [r["tool_use_id"] for r in results] == ["toolu_0", "toolu_1"]
    assert not any(r["is_error"] for r in results)
    assert (run.stopped, run.verdict.disposition, run.turns) == ("verdict", "malicious", 2)
    assert (run.usage.input_tokens, run.usage.cache_read_tokens) == (200, 100)


def test_tool_errors_go_back_to_the_model(alert, investigator):
    model = ScriptedModel(
        tool_use(("delete_account", {}),
                 ("account_timeline", {"account_id": alert["account_id"],
                                       "around": "2026-11-20T00:00:00", "hours": 500})),
        final_text(verdict(disposition="needs_human")),
    )
    run = investigate(alert["alert_id"], model, investigator)
    results = model.requests[1]["messages"][-1]["content"]
    assert all(r["is_error"] for r in results)
    assert "No tool named 'delete_account'" in results[0]["content"]
    assert "hours" in results[1]["content"]
    assert run.stopped == "verdict"  # the model read the errors and carried on


def test_a_wandering_run_stops_at_the_turn_limit(alert, investigator):
    model = ScriptedModel(tool_use(("search_runbooks", {"query": "vpn", "k": 1})),
                          repeat_last=True)
    run = investigate(alert["alert_id"], model, investigator, max_turns=3)
    assert (run.stopped, run.turns, run.verdict.disposition) == ("turn_limit", 3, "needs_human")


@pytest.mark.parametrize("stop_reason", ["refusal", "max_tokens"])
def test_no_verdict_means_a_person_decides(alert, investigator, stop_reason):
    run = investigate(alert["alert_id"], ScriptedModel(final_text("", stop_reason)),
                      investigator)
    assert (run.stopped, run.verdict.disposition) == (stop_reason, "needs_human")
    assert run.verdict.recommended_actions == ["none"]


def test_output_that_is_not_a_verdict_escalates(alert, investigator):
    run = investigate(alert["alert_id"], ScriptedModel(final_text("It's fine.")), investigator)
    assert (run.stopped, run.verdict.disposition) == ("invalid_output", "needs_human")


def test_citing_ids_no_tool_returned_escalates(alert, investigator):
    model = ScriptedModel(
        tool_use(("get_alert", {"alert_id": alert["alert_id"]})),
        final_text(verdict(evidence_event_ids=[alert["trigger_event_id"], "evt_made_up"],
                           runbook_chunk_ids=["account-takeover#containment"])),
    )
    run = investigate(alert["alert_id"], model, investigator)
    assert run.verdict.disposition == "needs_human"
    assert run.grounding_problems == [
        "event evt_made_up was not in any tool result",
        "runbook chunk account-takeover#containment was not in any tool result"]


def test_text_aimed_at_the_model_is_flagged(built, investigator):
    rows = db.rows(db.connect(built),
                   "SELECT account_id, ts FROM events WHERE user_agent = ? LIMIT 1",
                   [INJECTION_UA])
    assert rows, "the generator plants one injected user agent"
    result = investigator.run("account_timeline", {
        "account_id": rows[0]["account_id"], "around": rows[0]["ts"].isoformat(), "hours": 2})
    events = json.loads(result.content)["events"]
    flagged = [e for e in events if e.get("warning")]
    assert flagged and all(e["user_agent"] == INJECTION_UA for e in flagged)


def test_traces_record_every_step(alert, investigator, tmp_path):
    model = ScriptedModel(tool_use(("get_alert", {"alert_id": alert["alert_id"]})),
                          final_text(verdict()))
    run = investigate(alert["alert_id"], model, investigator, traces=tmp_path)
    kinds = [json.loads(line)["kind"]
             for line in run.trace_path.read_text(encoding="utf-8").splitlines()]
    assert kinds == ["model", "tool", "model", "verdict"]


def test_offline_agent_end_to_end(built, investigator):
    scores = evals.agent(built, OfflineModel(), investigator=investigator)
    assert scores.attacks > 0
    assert scores.caught == scores.attacks and scores.missed == 0
    assert scores.false_alarms == 0 and scores.ungrounded == 0
    assert scores.cost is None  # no price for a model that isn't one


def test_review_records_the_analysts_decisions(built, investigator, alert):
    run = Investigation(alert["alert_id"], "scripted", Verdict.model_validate_json(verdict(
        recommended_actions=["lock_account", "hold_payouts"])), "verdict", 1)
    answers = iter(["y", "", "n", "benign"])  # approve, decline, disagree, the right answer
    record = review(run, investigator, built, ask=lambda _: next(answers), show=lambda _: None)
    assert record["approved_actions"] == ["lock_account"]
    assert record["declined_actions"] == ["hold_payouts"]
    assert (record["analyst_agrees"], record["analyst_disposition"]) == (False, "benign")
    last = built.reviews_path.read_text(encoding="utf-8").splitlines()[-1]
    assert json.loads(last) == record
