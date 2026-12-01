"""The generator and the ingest step: deterministic data, and a lake that stays correct when
the stream repeats itself, arrives late or sends garbage."""

from __future__ import annotations

import hashlib
import json

from conftest import event, settings_in, write_raw

from triage import db, generate, pipeline


def digest(folder) -> str:
    h = hashlib.sha256()
    for path in sorted(folder.rglob("*.jsonl")):
        h.update(path.name.encode() + path.read_bytes())
    return h.hexdigest()


def test_generate_is_deterministic(tmp_path):
    one, two = settings_in(tmp_path / "one"), settings_in(tmp_path / "two")
    generate.generate(one, accounts=200, days=10, seed=3)
    generate.generate(two, accounts=200, days=10, seed=3)
    assert digest(one.raw_dir) == digest(two.raw_dir)


def test_built_lake_has_each_event_once(built):
    con = db.connect(built)
    stored, distinct = con.execute(
        "SELECT count(*), count(DISTINCT event_id) FROM events").fetchone()
    (truth,) = con.execute("SELECT count(*) FROM labels").fetchone()
    assert stored == distinct
    assert stored > 0 and truth > 0


def test_partitions_are_sorted_by_account_then_time(built):
    one_day = next(built.events_dir.glob("*/*.parquet"))
    rows = db.connect(built).execute(
        f"SELECT account_id, ts FROM read_parquet({db.sql_path(one_day)})").fetchall()
    assert rows == sorted(rows)


def test_ingest_dedupes_quarantines_and_is_idempotent(fresh):
    write_raw(fresh, "events-2026-11-01.jsonl", [
        event("evt_1", "2026-11-01T09:00:00"),
        event("evt_1", "2026-11-01T09:00:00"),  # delivered twice
        event("evt_2", "2026-11-01T09:05:00", "order_placed"),
        event("evt_3", "not a time"),
        event("evt_4", "2026-11-01T09:06:00", "teleport"),
        {"ts": "2026-11-01T09:07:00", "account_id": "acct_000001"},  # no event_id
    ])
    first = pipeline.ingest(fresh)
    assert (first.rows_read, first.quarantined, first.duplicates) == (6, 3, 1)
    assert first.events_stored == 2

    again = pipeline.ingest(fresh)
    assert again.files == 0  # the manifest says it's done

    rebuilt = pipeline.ingest(fresh, full=True)
    assert rebuilt.events_stored == 2  # rebuilding from scratch gives the same lake

    quarantine = db.sql_path(fresh.lake_dir / "quarantine" / "*.parquet")
    problems = {p for (p,) in db.connect(fresh).execute(
        f"SELECT problem FROM read_parquet({quarantine})").fetchall()}
    assert {"unreadable ts: not a time", "unknown event_type: teleport",
            "missing event_id"} <= problems


def test_late_events_rewrite_only_their_own_day(fresh):
    write_raw(fresh, "events-2026-11-01.jsonl", [event("evt_1", "2026-11-01T09:00:00")])
    write_raw(fresh, "events-2026-11-02.jsonl", [event("evt_2", "2026-11-02T09:00:00")])
    pipeline.ingest(fresh)
    day2 = fresh.events_dir / "event_date=2026-11-02" / "part-0.parquet"
    before = day2.stat().st_mtime_ns

    # Day 3's file carries an event from day 1 that arrived late, plus a repeat of evt_1.
    write_raw(fresh, "events-2026-11-03.jsonl", [
        event("evt_3", "2026-11-03T09:00:00"),
        event("evt_late", "2026-11-01T23:59:00"),
        event("evt_1", "2026-11-01T09:00:00"),
    ])
    report = pipeline.ingest(fresh)
    assert [str(d) for d in report.days_written] == ["2026-11-01", "2026-11-03"]
    assert report.duplicates == 1
    assert day2.stat().st_mtime_ns == before  # untouched

    con = db.connect(fresh)
    rows = con.execute(
        "SELECT event_id FROM events WHERE event_date = DATE '2026-11-01' ORDER BY ts").fetchall()
    assert rows == [("evt_1",), ("evt_late",)]


def test_a_growing_file_is_read_again(fresh):
    path = write_raw(fresh, "events-2026-11-01.jsonl", [event("evt_1", "2026-11-01T09:00:00")])
    pipeline.ingest(fresh)
    with path.open("a", encoding="utf-8") as f:  # the producer appends more
        f.write(json.dumps(event("evt_2", "2026-11-01T10:00:00")) + "\n")
    report = pipeline.ingest(fresh)
    assert report.files == 1 and report.duplicates == 1 and report.events_stored == 2
