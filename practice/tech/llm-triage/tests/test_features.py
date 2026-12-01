"""Features on hand-made timelines, where the right answer can be worked out by hand.

The most important test here is the point-in-time one: a feature for an event may only use
what was known when the event happened. If adding later events changes an earlier event's
features, the model trains on the future and looks better in testing than it ever will live.
"""

from __future__ import annotations

from datetime import date

import duckdb
import pytest
from conftest import event, write_raw

from triage import db, features, pipeline
from triage.features import FEATURES

DAY = date(2026, 11, 10)


def build(settings, *files: list[dict]) -> dict[str, dict]:
    """Ingest each list as one raw file, build DAY's features, return them by event id."""
    for n, rows in enumerate(files):
        write_raw(settings, f"events-{n}.jsonl", rows)
    pipeline.ingest(settings)
    accounts = settings.lake_dir / "accounts.parquet"
    if not accounts.exists():
        duckdb.sql(f"""COPY (SELECT 'acct_00000' || i AS account_id,
                                    TIMESTAMP '2026-01-01' AS created_at FROM range(10) t(i))
                       TO {db.sql_path(accounts)} (FORMAT parquet)""")
    features.build(settings, [DAY])
    return {r["event_id"]: r for r in db.rows(db.connect(settings), "SELECT * FROM features")}


LONDON = {"city": "London", "country": "GB", "lat": 51.51, "lon": -0.13}


def test_every_feature_is_written(fresh):
    row = build(fresh, [event("e1", "2026-11-10T09:00:00")])["e1"]
    assert set(FEATURES) <= set(row)


def test_device_and_country_are_known_only_after_a_login(fresh):
    f = build(fresh, [
        event("old", "2026-11-05T09:00:00"),  # the laptop, five days ago
        event("new1", "2026-11-10T09:00:00", device_id="dev_new", **LONDON),
        event("new2", "2026-11-10T10:00:00", device_id="dev_new", **LONDON),
        event("lap", "2026-11-10T11:00:00"),
    ])
    assert "old" not in f  # only DAY is built; earlier days are context
    assert (f["new1"]["device_known"], f["new1"]["country_known"]) == (False, False)
    assert (f["new2"]["device_known"], f["new2"]["country_known"]) == (True, True)
    assert f["lap"]["device_known"]


def test_impossible_travel_speed(fresh):
    f = build(fresh, [
        event("chicago", "2026-11-10T09:00:00"),
        event("london", "2026-11-10T10:00:00", **LONDON),  # an hour later, 6,350 km away
    ])
    assert f["chicago"]["km_from_prev_login"] is None  # nothing to compare with
    assert 6_200 < f["london"]["km_from_prev_login"] < 6_500
    assert 6_200 < f["london"]["kmh_from_prev_login"] < 6_500  # over 900 km/h: impossible


def test_failure_counts_look_back_one_hour(fresh):
    f = build(fresh, [
        event("f1", "2026-11-10T08:00:00", "login_failure"),  # more than an hour before
        event("f2", "2026-11-10T09:30:00", "login_failure"),
        event("f3", "2026-11-10T09:45:00", "login_failure", account_id="acct_000002"),
        event("ok", "2026-11-10T10:00:00"),
    ])
    assert f["ok"]["acct_fail_1h"] == 1  # f2; f3 is another account
    assert f["ok"]["ip_fail_1h"] == 2  # f2 and f3: same address
    assert f["ok"]["ip_accounts_24h"] == 2  # this account and acct_000002, before this row


def test_a_change_soon_after_a_new_device_login(fresh):
    f = build(fresh, [
        event("old", "2026-11-05T09:00:00"),
        event("login", "2026-11-10T09:00:00", device_id="dev_new"),
        event("change", "2026-11-10T09:05:00", "email_change", device_id="dev_new"),
    ])
    assert f["change"]["is_sensitive"]
    assert f["change"]["mins_since_new_device_login"] == pytest.approx(5)
    assert f["login"]["mins_since_new_device_login"] is None  # excludes itself


def test_features_never_see_the_future(fresh):
    early = [event("old", "2026-11-05T09:00:00"), event("e1", "2026-11-10T09:00:00")]
    before = build(fresh, early)["e1"]
    # Later the same day: failures, a new device, a change. None of it existed at 09:00.
    later = [
        event("x1", "2026-11-10T09:00:01", "login_failure"),
        event("x2", "2026-11-10T09:10:00", device_id="dev_x", **LONDON),
        event("x3", "2026-11-10T09:20:00", "payout_change", device_id="dev_x", **LONDON),
    ]
    after = build(fresh, early, later)["e1"]
    assert {k: before[k] for k in FEATURES} == {k: after[k] for k in FEATURES}


def test_late_events_mark_the_days_after_them_for_rebuild(fresh):
    write_raw(fresh, "events.jsonl", [event(f"d{d}", f"2026-11-{d:02d}T09:00:00")
                                      for d in range(1, 21)])
    pipeline.ingest(fresh)
    # Day 9 changed: its own features and those of the lookback days after it.
    assert features.affected_days(fresh, [date(2026, 11, 9)]) == [
        date(2026, 11, d) for d in range(9, 17)]
    # Days in the warm-up aren't built at all.
    assert features.affected_days(fresh, [date(2026, 11, 1)]) == [date(2026, 11, 8)]
