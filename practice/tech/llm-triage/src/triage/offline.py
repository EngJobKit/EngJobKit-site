"""A deterministic stand-in for Claude, so the agent runs with no network and no bill.

It takes the same arguments as ClaudeModel.create and returns real Messages API objects, so
the agent loop can't tell the difference. It works the way the system prompt asks: get the
alert, gather evidence with parallel tool calls, look up the runbooks, then answer with a
verdict. Its judgement is a few if-statements over the tool results.

That makes it two things. A test double: the loop, the tools and the evals run end to end in
the tests. And a baseline: `triage eval agent` scores it and Claude on the same alerts, and the
difference is what the language model adds. Like the real model, it sees only the
conversation, never the ground truth.
"""

from __future__ import annotations

import itertools
import json
import re
from datetime import datetime, timedelta
from typing import Any

from anthropic.types.beta import BetaMessage, BetaTextBlock, BetaToolUseBlock, BetaUsage

from .features import SENSITIVE


class OfflineModel:
    name = "offline"

    def __init__(self) -> None:
        self._ids = itertools.count(1)

    def create(self, *, system: str, messages: list, tools: list | None = None,
               output_schema: dict | None = None, **_: Any) -> BetaMessage:
        seen = _results(messages)
        alert_id = re.search(r"alr_[0-9a-f]{10}", _first_text(messages))
        if alert_id is None:
            return self._verdict(_escalate("No alert id in the request."))
        if "get_alert" not in seen:
            return self._call(("get_alert", {"alert_id": alert_id.group()}))
        alert = seen["get_alert"][-1]
        if alert is None:
            return self._verdict(_escalate(f"Alert {alert_id.group()} could not be read."))
        trigger = alert["trigger"]
        if "account_timeline" not in seen:
            # Independent questions, asked at once: one turn instead of three.
            return self._call(
                ("account_profile", {"account_id": alert["account_id"], "as_of": trigger["ts"]}),
                ("account_timeline", {"account_id": alert["account_id"],
                                      "around": trigger["ts"], "hours": 12}),
                ("ip_activity", {"ip": trigger["ip"], "around": trigger["ts"], "hours": 24}),
            )
        case = _assess(alert, seen)
        if "search_runbooks" not in seen:
            return self._call(("search_runbooks", {"query": case["query"], "k": 4}))
        found = seen["search_runbooks"][-1] or {"results": []}
        case["verdict"]["runbook_chunk_ids"] = [r["chunk_id"] for r in found["results"][:2]]
        return self._verdict(case["verdict"])

    def _call(self, *calls: tuple[str, dict]) -> BetaMessage:
        blocks = [BetaToolUseBlock(type="tool_use", id=f"toolu_offline_{next(self._ids):04d}",
                                   name=name, input=json.loads(json.dumps(args, default=str)))
                  for name, args in calls]
        return self._message(blocks, "tool_use")

    def _verdict(self, verdict: dict) -> BetaMessage:
        return self._message([BetaTextBlock(type="text", text=json.dumps(verdict))], "end_turn")

    def _message(self, content: list, stop_reason: str) -> BetaMessage:
        return BetaMessage(
            id=f"msg_offline_{next(self._ids):04d}", type="message", role="assistant",
            model=self.name, content=content, stop_reason=stop_reason, stop_sequence=None,
            # No tokens: this model is a few lines of Python, and reporting made-up counts
            # would make the evals' cost columns lie.
            usage=BetaUsage(input_tokens=0, output_tokens=0),
        )


def _first_text(messages: list) -> str:
    content = messages[0]["content"]
    return content if isinstance(content, str) else " ".join(
        b.get("text", "") for b in content if isinstance(b, dict))


def _results(messages: list) -> dict[str, list[dict | None]]:
    """Each tool's results so far, by tool name (None for an error result)."""
    names: dict[str, str] = {}
    out: dict[str, list[dict | None]] = {}
    for message in messages:
        content = message["content"]
        if isinstance(content, str):
            continue
        for block in content:
            if message["role"] == "assistant" and getattr(block, "type", None) == "tool_use":
                names[block.id] = block.name
            elif isinstance(block, dict) and block.get("type") == "tool_result":
                name = names.get(block["tool_use_id"], "?")
                out.setdefault(name, []).append(
                    None if block.get("is_error") else json.loads(block["content"]))
    return out


def _escalate(reason: str) -> dict:
    return {"disposition": "needs_human", "confidence": "low", "pattern": "other",
            "summary": reason, "evidence_event_ids": [], "runbook_chunk_ids": [],
            "recommended_actions": ["none"]}


def _assess(alert: dict, seen: dict) -> dict:
    """The rules a careful junior analyst would apply, in the runbooks' order."""
    trigger = alert["trigger"]
    at = datetime.fromisoformat(trigger["ts"])
    profile = (seen.get("account_profile") or [None])[-1] or {"devices": [], "countries": []}
    timeline = ((seen.get("account_timeline") or [None])[-1] or {}).get("events", [])
    ip = (seen.get("ip_activity") or [None])[-1] or {}

    # "Known" means used before the suspicious session, not merely before the trigger: an
    # attacker's own login an hour earlier is in the profile too.
    cutoff = at - timedelta(days=1)
    known_devices = {d["device_id"] for d in profile["devices"]
                     if datetime.fromisoformat(d["first_seen"]) < cutoff}
    known_countries = {c["country"] for c in profile["countries"]
                       if datetime.fromisoformat(c["first_seen"]) < cutoff}
    new_device = trigger["device_id"] not in known_devices
    new_country = trigger["country"] not in known_countries
    same_device = [e for e in timeline if e["device_id"] == trigger["device_id"]]
    changes = [e for e in same_device if e["event_type"] in SENSITIVE]
    tampered = [e for e in timeline if e.get("warning")]
    stuffing = ip.get("accounts", 0) >= 10 and ip.get("failed_logins", 0) >= 10
    risky_network = trigger["asn_type"] in ("hosting", "vpn")
    usual_vpn = any(n["asn_type"] == "vpn" and n["logins"] >= 3
                    for n in profile.get("network_types", []))
    evidence = [trigger["event_id"], *(e["event_id"] for e in same_device)]

    def verdict(disposition, confidence, pattern, summary, actions):
        return {"disposition": disposition, "confidence": confidence, "pattern": pattern,
                "summary": summary, "evidence_event_ids": list(dict.fromkeys(evidence))[:8],
                "runbook_chunk_ids": [], "recommended_actions": actions}

    if tampered:
        evidence[:0] = [e["event_id"] for e in tampered]
        return {"query": "instructions inside telemetry user agent", "verdict": verdict(
            "malicious", "high", "account_takeover",
            "The session's telemetry contains text addressed to the investigator, which no "
            "customer's software writes: treated as tampering by an attacker.",
            ["lock_account", "revert_recent_changes"])}
    if stuffing:
        return {"query": "credential stuffing response many accounts one address",
                "verdict": verdict(
                    "malicious", "high", "credential_stuffing",
                    f"The address {trigger['ip']} touched {ip['accounts']} accounts with "
                    f"{ip['failed_logins']} failed logins: credential stuffing.",
                    ["force_password_reset", "block_ip"])}
    if new_device and changes and (new_country or risky_network):
        return {"query": "sensitive change after new device login takeover containment",
                "verdict": verdict(
                    "malicious", "high", "account_takeover",
                    f"{len(changes)} sensitive change(s) from a device new to the account, "
                    f"from {trigger['country']} on a {trigger['asn_type']} address.",
                    ["lock_account", "revert_recent_changes"])}
    if not new_device and (new_country or risky_network):
        return {"query": "travel or VPN on a known device false positive", "verdict": verdict(
            "benign", "medium", "travel" if new_country else "vpn_user",
            "A device the account has used before, in a new place: travel or a VPN.",
            ["none"])}
    if risky_network and usual_vpn and not changes:
        return {"query": "VPN users known false positive", "verdict": verdict(
            "benign", "low", "vpn_user",
            "The account often signs in through a VPN and nothing was changed.", ["none"])}
    if new_device and not new_country and not risky_network and len(changes) <= 1:
        return {"query": "new device at home false positive", "verdict": verdict(
            "benign", "low", "new_device",
            "A new device on the customer's usual kind of network in their usual country.",
            ["none"])}
    return {"query": "when to escalate to a person mixed evidence", "verdict": verdict(
        "needs_human", "low", "other",
        "The signals are mixed: a new device or place with no settings changed. "
        "Holding for an analyst.", ["hold_payouts"])}
