"""Features: what was known about each event at the moment it happened.

The rule that matters most is point-in-time correctness. A feature for an event at 10:00 may
only use events before 10:00. Every window below ends at the current row and excludes it, so
"failed logins in the last hour" means the hour before, never including this event or anything
after it. A feature that peeks ahead looks brilliant in training and can't exist when scoring
live, where the future hasn't happened yet: that's label leakage, and it's the most common way
an offline model's numbers turn out to be fiction.

Features are built one day at a time. Day D reads D and the lookback days before it (its
windows need that history) and writes only D's rows. A late event on day D changes the history
of the days after it, so after an ingest the pipeline rebuilds the touched days and the
lookback days that follow them.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import date, timedelta

from . import db
from .config import Settings

SENSITIVE = ("password_reset", "email_change", "mfa_disabled", "payout_change")
SCORED = ("login_success", *SENSITIVE)  # the events the model scores
FEATURES = [
    "is_login", "is_sensitive", "hour", "account_age_days",
    "is_hosting", "is_vpn", "is_mobile",
    "acct_fail_1h", "ip_fail_1h", "ip_accounts_24h",
    "device_known", "country_known",
    "km_from_prev_login", "kmh_from_prev_login",
    "mins_since_new_device_login", "sensitive_1h", "ua_automation",
]


def _in(values: tuple[str, ...]) -> str:
    return "(" + ", ".join(f"'{v}'" for v in values) + ")"


FEATURE_SQL = """
WITH win AS (
    -- The day being built and the lookback days before it. The filter is on the partition
    -- column, so DuckDB opens only those days' files.
    SELECT e.*, u.ua_class
    FROM events e LEFT JOIN ua_labels u USING (user_agent)
    WHERE e.event_date BETWEEN DATE '{day}' - INTERVAL {lookback} DAY AND DATE '{day}'
),
windowed AS (
    SELECT *,
        count(*) FILTER (WHERE event_type = 'login_failure') OVER acct_1h AS acct_fail_1h,
        count(*) FILTER (WHERE event_type = 'login_failure') OVER ip_1h AS ip_fail_1h,
        -- Credential stuffing in one number: how many accounts this address touched.
        count(DISTINCT account_id) OVER ip_24h AS ip_accounts_24h,
        -- A device or country counts as known after a successful login from it.
        count(*) FILTER (WHERE event_type = 'login_success') OVER acct_device > 0
            AS device_known,
        count(*) FILTER (WHERE event_type = 'login_success') OVER acct_country > 0
            AS country_known,
        count(*) FILTER (WHERE event_type IN {sensitive}) OVER acct_1h AS sensitive_1h,
        -- Where and when this account last signed in, for impossible travel.
        last_value(CASE WHEN event_type = 'login_success' THEN lat END IGNORE NULLS)
            OVER acct_before AS prev_lat,
        last_value(CASE WHEN event_type = 'login_success' THEN lon END IGNORE NULLS)
            OVER acct_before AS prev_lon,
        last_value(CASE WHEN event_type = 'login_success' THEN ts END IGNORE NULLS)
            OVER acct_before AS prev_ts
    FROM win
    WINDOW
        acct_1h AS (PARTITION BY account_id ORDER BY ts
                    RANGE BETWEEN INTERVAL 1 HOUR PRECEDING AND CURRENT ROW EXCLUDE CURRENT ROW),
        ip_1h AS (PARTITION BY ip ORDER BY ts
                  RANGE BETWEEN INTERVAL 1 HOUR PRECEDING AND CURRENT ROW EXCLUDE CURRENT ROW),
        ip_24h AS (PARTITION BY ip ORDER BY ts
                   RANGE BETWEEN INTERVAL 24 HOURS PRECEDING AND CURRENT ROW EXCLUDE CURRENT ROW),
        acct_device AS (PARTITION BY account_id, device_id ORDER BY ts
                        RANGE BETWEEN INTERVAL {lookback} DAYS PRECEDING AND CURRENT ROW
                        EXCLUDE CURRENT ROW),
        acct_country AS (PARTITION BY account_id, country ORDER BY ts
                         RANGE BETWEEN INTERVAL {lookback} DAYS PRECEDING AND CURRENT ROW
                         EXCLUDE CURRENT ROW),
        -- A ROWS frame counts rows, so two events with the same ts need a tie-breaker, or
        -- which one is "previous" changes from run to run.
        acct_before AS (PARTITION BY account_id ORDER BY ts, event_id
                        ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING)
),
sequenced AS (
    -- Features built on other features: a settings change shortly after a login from a
    -- device the account had never used is the core takeover pattern.
    SELECT *,
        max(CASE WHEN event_type = 'login_success' AND NOT device_known THEN ts END) OVER (
            PARTITION BY account_id ORDER BY ts
            RANGE BETWEEN INTERVAL 24 HOURS PRECEDING AND CURRENT ROW EXCLUDE CURRENT ROW
        ) AS last_new_device_login
    FROM windowed
)
SELECT
    s.event_id, s.ts, s.account_id, s.event_type, s.ip, s.asn_type, s.country, s.city,
    s.device_id,
    s.event_type = 'login_success' AS is_login,
    s.event_type IN {sensitive} AS is_sensitive,
    hour(s.ts) AS hour,
    date_diff('day', a.created_at, s.ts) AS account_age_days,
    s.asn_type = 'hosting' AS is_hosting,
    s.asn_type = 'vpn' AS is_vpn,
    s.asn_type = 'mobile' AS is_mobile,
    s.acct_fail_1h, s.ip_fail_1h, s.ip_accounts_24h, s.device_known, s.country_known,
    km_between(s.prev_lat, s.prev_lon, s.lat, s.lon) AS km_from_prev_login,
    -- Speed needs a floor on the time: two logins a second apart aren't "infinitely fast".
    km_between(s.prev_lat, s.prev_lon, s.lat, s.lon)
        / greatest(date_diff('second', s.prev_ts, s.ts) / 3600.0, 1 / 60.0) AS kmh_from_prev_login,
    date_diff('second', s.last_new_device_login, s.ts) / 60.0 AS mins_since_new_device_login,
    s.sensitive_1h,
    -- From the LLM labels (enrich.py); NULL until the user agent has been labelled.
    CASE WHEN s.ua_class IS NULL THEN NULL ELSE s.ua_class = 'automation' END AS ua_automation
FROM sequenced s
LEFT JOIN accounts a USING (account_id)
WHERE s.event_date = DATE '{day}' AND s.event_type IN {scored}
ORDER BY s.ts, s.event_id
"""


@dataclass
class FeatureReport:
    days: list[date]
    rows: int


def buildable_days(settings: Settings) -> list[date]:
    """Every stored day after the warm-up."""
    con = db.connect(settings)
    days = [d for (d,) in con.execute(
        "SELECT DISTINCT event_date FROM events ORDER BY 1").fetchall()]
    if not days:
        return []
    first = days[0] + timedelta(days=settings.warmup_days)
    return [d for d in days if d >= first]


def affected_days(settings: Settings, touched: list[date]) -> list[date]:
    """The days whose features change when events land on `touched`: those days and the
    lookback days after each (their windows include it)."""
    out = set()
    for day in touched:
        out.update(day + timedelta(days=i) for i in range(settings.lookback_days + 1))
    return sorted(out & set(buildable_days(settings)))


def build(settings: Settings, days: list[date] | None = None) -> FeatureReport:
    days = buildable_days(settings) if days is None else days
    con = db.connect(settings)
    if not settings.ua_labels_path.is_file():
        con.execute("CREATE TEMP TABLE ua_labels (user_agent VARCHAR, ua_class VARCHAR)")
    total = 0
    for day in days:
        folder = settings.features_dir / f"event_date={day:%Y-%m-%d}"
        folder.mkdir(parents=True, exist_ok=True)
        tmp, target = folder / "part-0.parquet.tmp", folder / "part-0.parquet"
        sql = FEATURE_SQL.format(day=f"{day:%Y-%m-%d}", lookback=settings.lookback_days,
                                 sensitive=_in(SENSITIVE), scored=_in(SCORED))
        con.execute(f"COPY ({sql}) TO {db.sql_path(tmp)} (FORMAT parquet)")
        (rows,) = con.execute(f"SELECT count(*) FROM read_parquet({db.sql_path(tmp)})").fetchone()
        os.replace(tmp, target)
        total += rows
    return FeatureReport(days, total)
