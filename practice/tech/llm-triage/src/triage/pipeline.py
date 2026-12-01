"""Ingest: raw JSON lines in, clean Parquet partitions out, safely re-runnable.

The raw stream is delivered at least once, out of order, and sometimes broken. This step:

1. reads only the raw files it hasn't ingested before (a manifest records them),
2. reads every field as text and casts it itself (schema on read), so one bad value can't
   fail the whole file, and sets aside rows it can't use in a quarantine with the reason,
3. drops duplicates by event_id, against both the new rows and what's already stored,
4. rewrites each day the new rows touch as one sorted Parquet file, replacing the old one
   atomically, so a reader never sees half a file and a crash leaves the old data intact.

Running it twice changes nothing (it's idempotent), and a late event lands in the right day
whenever it arrives. That's the property that makes retries and backfills safe.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from datetime import date, datetime

from . import db
from .config import Settings

EVENT_TYPES = (
    "login_success", "login_failure", "password_reset", "email_change", "mfa_disabled",
    "payout_change", "order_placed",
)
TEXT_COLUMNS = [
    "event_id", "ts", "account_id", "event_type", "ip", "asn", "asn_name", "asn_type",
    "country", "city", "lat", "lon", "device_id", "user_agent",
]


@dataclass
class IngestReport:
    files: int = 0
    rows_read: int = 0
    quarantined: int = 0
    duplicates: int = 0
    events_stored: int = 0
    days_written: list[date] = field(default_factory=list)


def ingest(settings: Settings, full: bool = False) -> IngestReport:
    manifest_path = settings.lake_dir / "_ingested.json"
    if full:
        manifest_path.unlink(missing_ok=True)
        for old in settings.events_dir.glob("*/*.parquet"):
            old.unlink()
    manifest: dict[str, int] = (
        json.loads(manifest_path.read_text()) if manifest_path.is_file() else {}
    )
    # A file counts as new if it's unknown or has grown (a producer still appending to it).
    new_files = [
        p for p in sorted(settings.raw_dir.glob("*.jsonl"))
        if manifest.get(p.name) != p.stat().st_size
    ]
    report = IngestReport(files=len(new_files))
    if not new_files:
        return report

    con = db.connect(settings)
    columns = "{" + ", ".join(f"'{c}': 'VARCHAR'" for c in TEXT_COLUMNS) + "}"
    files = "[" + ", ".join(db.sql_path(p) for p in new_files) + "]"
    con.execute(f"""
        CREATE TEMP TABLE staged AS
        SELECT *, filename AS source_file
        FROM read_json({files}, format = 'newline_delimited', columns = {columns},
                       filename = true)
    """)
    event_types = ", ".join(f"'{t}'" for t in EVENT_TYPES)
    con.execute(f"""
        CREATE TEMP TABLE typed AS
        SELECT event_id, try_cast(ts AS TIMESTAMP) AS ts, account_id, event_type, ip,
               try_cast(asn AS INTEGER) AS asn, asn_name, asn_type, country, city,
               try_cast(lat AS DOUBLE) AS lat, try_cast(lon AS DOUBLE) AS lon,
               device_id, user_agent, parse_filename(source_file) AS source_file,
               CASE WHEN event_id IS NULL THEN 'missing event_id'
                    WHEN account_id IS NULL THEN 'missing account_id'
                    WHEN try_cast(ts AS TIMESTAMP) IS NULL
                         THEN 'unreadable ts: ' || coalesce(ts, 'null')
                    WHEN event_type NOT IN ({event_types}) THEN 'unknown event_type: ' || event_type
               END AS problem
        FROM staged
    """)
    (report.rows_read,) = con.execute("SELECT count(*) FROM typed").fetchone()
    (report.quarantined,) = con.execute(
        "SELECT count(*) FROM typed WHERE problem IS NOT NULL").fetchone()
    if report.quarantined:
        quarantine = settings.lake_dir / "quarantine"
        quarantine.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%dT%H%M%S%f")
        con.execute(f"COPY (SELECT * FROM typed WHERE problem IS NOT NULL) "
                    f"TO {db.sql_path(quarantine / f'{stamp}.parquet')} (FORMAT parquet)")

    days = [d for (d,) in con.execute(
        "SELECT DISTINCT CAST(ts AS DATE) FROM typed WHERE problem IS NULL ORDER BY 1"
    ).fetchall()]
    for day in days:
        report.duplicates += _rewrite_day(con, settings, day)
    report.days_written = days

    # Commit point: only now are the files recorded as ingested. A crash before this line
    # means they're read again next time, which is harmless, because writing is idempotent.
    manifest.update({p.name: p.stat().st_size for p in new_files})
    settings.lake_dir.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=1, sort_keys=True))
    (report.events_stored,) = db.connect(settings).execute(
        "SELECT count(*) FROM events").fetchone()
    return report


def _rewrite_day(con, settings: Settings, day: date) -> int:
    """Merge the new rows for one day into its partition. Returns the duplicates dropped."""
    folder = settings.events_dir / f"event_date={day:%Y-%m-%d}"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "part-0.parquet"
    existing = (
        f"SELECT * FROM {db.sql_path(target)}" if target.is_file()
        else "SELECT * EXCLUDE (problem) FROM typed WHERE false"
    )
    con.execute(f"""
        CREATE OR REPLACE TEMP TABLE merged AS
        SELECT * EXCLUDE (problem) FROM typed
        WHERE problem IS NULL AND CAST(ts AS DATE) = DATE '{day:%Y-%m-%d}'
        UNION ALL BY NAME
        SELECT * FROM ({existing})
    """)
    (before,) = con.execute("SELECT count(*) FROM merged").fetchone()
    tmp = folder / "part-0.parquet.tmp"
    # One row per event_id: the first delivery wins. Sorting by account and time puts each
    # account's events together, so Parquet's per-row-group min/max statistics let a lookup
    # for one account skip most of the file, and similar values compress better.
    con.execute(f"""
        COPY (
            SELECT * FROM merged
            QUALIFY row_number() OVER (PARTITION BY event_id ORDER BY source_file) = 1
            ORDER BY account_id, ts
        ) TO {db.sql_path(tmp)} (FORMAT parquet, COMPRESSION zstd)
    """)
    (after,) = con.execute(f"SELECT count(*) FROM read_parquet({db.sql_path(tmp)})").fetchone()
    os.replace(tmp, target)  # atomic on one filesystem: readers see the old file or the new one
    return before - after
