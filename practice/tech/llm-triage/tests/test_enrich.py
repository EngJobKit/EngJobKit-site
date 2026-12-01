"""LLM enrichment: label each distinct value once, cache the labels, and build Batches API
requests the way the API wants them. The Claude labeler runs against a fake client."""

from __future__ import annotations

import json
from types import SimpleNamespace

from conftest import event, write_raw

from triage import db, enrich, pipeline
from triage.generate import BOT_UAS, INJECTION_UA

BROWSER = "Mozilla/5.0 (Windows NT 10.0) Chrome/130.0"


class CountingLabeler:
    def __init__(self, name: str = "counting"):
        self.name = name
        self.asked: list[list[str]] = []

    def label(self, user_agents):
        self.asked.append(user_agents)
        return {ua: enrich.UALabel(ua_class="browser", reason="test") for ua in user_agents}


def lake_with_user_agents(settings, *uas: str) -> None:
    rows = [event(f"e{i}", f"2026-11-01T09:{i % 60:02d}:00", user_agent=ua)
            for i, ua in enumerate(uas * 50)]  # many events, few distinct strings
    write_raw(settings, "events.jsonl", rows)
    pipeline.ingest(settings)


def test_rules_catch_automation_and_tampering():
    labels = enrich.RuleLabeler().label([BROWSER, BOT_UAS[0], INJECTION_UA])
    assert labels[BROWSER].ua_class == "browser"
    assert labels[BOT_UAS[0]].ua_class == "automation"
    assert labels[INJECTION_UA].ua_class == "automation"


def test_each_distinct_value_is_labelled_once_then_cached(fresh):
    lake_with_user_agents(fresh, BROWSER, "curl/8.0", "okhttp/4.12")
    labeler = CountingLabeler()
    first = enrich.label_user_agents(fresh, labeler)
    assert (first.events, first.distinct, first.sent) == (150, 3, 3)
    assert sorted(labeler.asked[0]) == sorted([BROWSER, "curl/8.0", "okhttp/4.12"])

    second = enrich.label_user_agents(fresh, labeler)
    assert (second.cached, second.sent) == (3, 0)
    assert len(labeler.asked) == 1  # the model wasn't called again


def test_a_different_labeler_relabels_everything(fresh):
    lake_with_user_agents(fresh, BROWSER, "curl/8.0")
    enrich.label_user_agents(fresh, CountingLabeler("first"))
    report = enrich.label_user_agents(fresh, CountingLabeler("second"))
    assert (report.cached, report.sent) == (0, 2)
    rows = db.rows(db.connect(fresh), "SELECT user_agent, labeler FROM ua_labels")
    assert len(rows) == 2 and {r["labeler"] for r in rows} == {"second"}  # one label per value


class FakeBatches:
    """Just enough of client.messages.batches: results come back in a different order."""

    def __init__(self, answers: dict[str, object]):
        self.answers = answers  # user agent -> label dict, "error", or raw text
        self.requests: list[dict] = []
        self.polls = 0

    def create(self, requests):
        self.requests = requests
        return SimpleNamespace(id="msgbatch_1", processing_status="in_progress")

    def retrieve(self, batch_id):
        self.polls += 1
        return SimpleNamespace(id=batch_id, processing_status="ended")

    def results(self, batch_id):
        for request in reversed(self.requests):
            ua = request["params"]["messages"][0]["content"].removeprefix(
                "<user_agent>").removesuffix("</user_agent>")
            answer = self.answers[ua]
            if answer == "error":
                result = SimpleNamespace(type="errored")
            else:
                text = answer if isinstance(answer, str) else json.dumps(answer)
                message = SimpleNamespace(content=[SimpleNamespace(type="text", text=text)])
                result = SimpleNamespace(type="succeeded", message=message)
            yield SimpleNamespace(custom_id=request["custom_id"], result=result)


def test_batch_requests_and_results(fresh):
    batches = FakeBatches({
        BROWSER: {"ua_class": "browser", "reason": "a desktop browser"},
        "curl/8.0": {"ua_class": "automation", "reason": "a command-line client"},
        "broken": "not json",
        "failed": "error",
    })
    client = SimpleNamespace(messages=SimpleNamespace(batches=batches))
    labeler = enrich.ClaudeBatchLabeler("claude-opus-5-5", client=client, poll_seconds=0)
    labels = labeler.label([BROWSER, "curl/8.0", "broken", "failed"])

    # Matched by custom_id although the results came back reversed; failures left out, so
    # the next run asks again.
    assert {ua: label.ua_class for ua, label in labels.items()} == {
        BROWSER: "browser", "curl/8.0": "automation"}
    assert batches.polls == 1

    request = batches.requests[0]
    assert request["custom_id"] == enrich.ua_hash(BROWSER)
    params = request["params"]
    assert params["model"] == "claude-opus-5-5"
    assert params["system"][0]["cache_control"] == {"type": "ephemeral"}
    assert params["output_config"]["effort"] == "low"
    assert params["output_config"]["format"]["type"] == "json_schema"
    assert "temperature" not in params
