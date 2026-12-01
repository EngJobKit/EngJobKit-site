"""The risk model: features in, a probability per event out, alerts for a person to review.

Three choices carry most of the weight:

- Split by time, not at random. Train on earlier days, test on later ones. A random split puts
  events from the same attack in both halves, and the model is graded on attacks it has already
  seen. In production it only ever scores the future.
- Measure what matters with rare positives. Attacks are well under 1% of events, so accuracy
  is useless (calling everything benign scores 99.8%). Average precision (the area under the
  precision-recall curve) and precision and recall at the chosen threshold are the numbers.
- Pick the threshold from capacity. Analysts can review so many alerts a day. The threshold
  is the score that keeps the alert volume inside that budget on validation days; precision
  and recall at that threshold are the trade-off it buys.
"""

from __future__ import annotations

import hashlib
import pickle
from dataclasses import dataclass

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, precision_score, recall_score

from . import db
from .config import Settings
from .features import FEATURES


@dataclass
class TrainReport:
    train_rows: int
    test_rows: int
    test_positives: int
    test_days: int
    threshold: float
    average_precision: float
    precision: float
    recall: float
    alerts_per_day: float
    rules_average_precision: float


def _frame(settings: Settings) -> dict[str, np.ndarray]:
    con = db.connect(settings)
    cols = ", ".join(f"f.{c}" for c in FEATURES)
    # fetchnumpy: columns straight into numpy arrays (masked where NULL), no DataFrame needed.
    return con.execute(f"""
        SELECT f.event_id, f.ts, f.event_date, {cols},
               coalesce(l.malicious, false) AS label
        FROM features f LEFT JOIN labels l USING (event_id)
        ORDER BY f.ts, f.event_id  -- a fixed row order, so training is repeatable
    """).fetchnumpy()


def floats(column: np.ndarray) -> np.ndarray:
    """A column as floats, with NULL as NaN."""
    if np.ma.isMaskedArray(column):
        return column.astype(float).filled(np.nan)
    return np.asarray(column, dtype=float)


def matrix(data: dict[str, np.ndarray]) -> np.ndarray:
    """The feature columns as floats. The model handles NaN (unknown) natively."""
    return np.column_stack([floats(data[c]) for c in FEATURES])


def rules_score(data: dict[str, np.ndarray]) -> np.ndarray:
    """The baseline: the hand-written rules a team starts with. The model has to beat this."""
    x = {c: np.nan_to_num(floats(data[c])) for c in FEATURES}
    return (
        (x["kmh_from_prev_login"] > 900).astype(int)
        + (x["ip_accounts_24h"] >= 10)
        + ((x["device_known"] == 0) & (x["country_known"] == 0))
        + ((x["is_sensitive"] == 1) & (x["mins_since_new_device_login"] > 0)
           & (x["mins_since_new_device_login"] < 60))
    )


def train(settings: Settings, test_days: int = 5, validation_days: int = 3,
          alerts_per_day: int = 20) -> TrainReport:
    data = _frame(settings)
    if not data["label"].any():
        raise ValueError("no malicious events in the features: generate more data")
    days = np.unique(data["event_date"])
    test_start = days[-test_days]
    valid_start = days[-test_days - validation_days]
    fit_part = data["event_date"] < valid_start
    valid_part = (data["event_date"] >= valid_start) & (data["event_date"] < test_start)
    test_part = data["event_date"] >= test_start
    X, y = matrix(data), data["label"].astype(int)

    def fit(rows: np.ndarray) -> HistGradientBoostingClassifier:
        # Gradient-boosted trees: the default for tabular features. They need no scaling,
        # take missing values as they are, and find interactions such as "new device AND
        # hosting address". class_weight="balanced" stops the rare class being ignored.
        model = HistGradientBoostingClassifier(
            max_iter=300, learning_rate=0.05, max_leaf_nodes=15, l2_regularization=1.0,
            class_weight="balanced", random_state=0)
        return model.fit(X[rows], y[rows])

    # The threshold comes from validation days the model didn't train on: the score of the
    # n-th highest event, where n is the alert budget for those days.
    model = fit(fit_part)
    valid_scores = np.sort(model.predict_proba(X[valid_part])[:, 1])[::-1]
    budget = alerts_per_day * validation_days
    threshold = float(valid_scores[min(budget, len(valid_scores)) - 1])

    # Then retrain on everything before the test days, and grade once on the test days.
    model = fit(fit_part | valid_part)
    test_scores = model.predict_proba(X[test_part])[:, 1]
    flagged = test_scores >= threshold
    report = TrainReport(
        train_rows=int((fit_part | valid_part).sum()),
        test_rows=int(test_part.sum()),
        test_positives=int(y[test_part].sum()),
        test_days=test_days,
        threshold=threshold,
        average_precision=float(average_precision_score(y[test_part], test_scores)),
        precision=float(precision_score(y[test_part], flagged, zero_division=0)),
        recall=float(recall_score(y[test_part], flagged, zero_division=0)),
        alerts_per_day=float(flagged.sum() / test_days),
        rules_average_precision=float(
            average_precision_score(y[test_part], rules_score(data)[test_part])),
    )
    # The model that was graded is the one that's saved, with the day its live period starts.
    # Pickle runs code when loaded: only ever load a model file you wrote yourself.
    settings.model_path.write_bytes(pickle.dumps({
        "model": model,
        "features": FEATURES,
        "threshold": threshold,
        "live_from": test_start.astype("datetime64[D]").item(),
        "report": report,
    }))
    return report


@dataclass
class ScoreReport:
    scored: int
    alerts: int


def score(settings: Settings) -> ScoreReport:
    """Score the live period (the days after training) and group the events over the
    threshold into alerts: one per account per day, triggered by its highest-scoring event.

    Scoring the training days too would grade the model on answers it learned, and flood the
    queue: a threshold only means something on data the model hasn't seen."""
    saved = pickle.loads(settings.model_path.read_bytes())
    if saved["features"] != FEATURES:
        raise ValueError("the model was trained on different features: run `triage train`")
    con = db.connect(settings)
    cols = ", ".join(FEATURES)
    data = con.execute(
        f"SELECT event_id, ts, event_date, account_id, event_type, ip, country, {cols} "
        "FROM features WHERE event_date >= ? ORDER BY ts", [saved["live_from"]]).fetchnumpy()
    scores = saved["model"].predict_proba(matrix(data))[:, 1]
    hits = np.flatnonzero(scores >= saved["threshold"])

    groups: dict[tuple, list[int]] = {}
    for i in hits:
        groups.setdefault((data["account_id"][i], data["event_date"][i]), []).append(int(i))
    alerts = []
    for (account_id, day), members in groups.items():
        top = max(members, key=lambda i: scores[i])
        key = f"{account_id}:{day}"
        alerts.append({
            "alert_id": "alr_" + hashlib.sha256(key.encode()).hexdigest()[:10],
            "account_id": str(account_id),
            "alert_date": day.astype("datetime64[D]").item(),
            "score": round(float(scores[top]), 4),
            "trigger_event_id": str(data["event_id"][top]),
            "trigger_ts": data["ts"][top].astype("datetime64[s]").item(),
            "event_ids": [str(data["event_id"][i]) for i in members],
            "signals": signals({c: data[c][top] for c in data}),
        })
    _write_alerts(con, settings, alerts)
    return ScoreReport(len(scores), len(alerts))


def signals(row: dict) -> list[str]:
    """The trigger event's features as sentences an analyst (or an LLM) can read."""
    def val(name):
        v = row[name]
        if v is np.ma.masked or v is None or (isinstance(v, float) and np.isnan(v)):
            return None
        return v.item() if isinstance(v, np.generic) else v

    out = []
    if val("device_known") is False:
        out.append("first successful login from this device in the lookback window")
    if val("country_known") is False:
        out.append(f"first successful login from {row['country']} in the lookback window")
    if (kmh := val("kmh_from_prev_login")) and kmh > 900:
        out.append(f"{kmh:,.0f} km/h from the previous login "
                   f"({val('km_from_prev_login'):,.0f} km away)")
    if val("is_hosting"):
        out.append("address belongs to a hosting provider")
    if val("is_vpn"):
        out.append("address belongs to a VPN provider")
    if (n := val("ip_accounts_24h")) and n >= 5:
        out.append(f"this address touched {n} other accounts in the previous 24 hours "
                   f"({val('ip_fail_1h')} failed logins in the last hour)")
    if (n := val("acct_fail_1h")) and n >= 2:
        out.append(f"{n} failed logins on the account in the previous hour")
    if val("is_sensitive") and (m := val("mins_since_new_device_login")) is not None:
        out.append(f"{row['event_type']} {m:.0f} minutes after a login from a new device")
    if val("ua_automation"):
        out.append("user agent labelled as automation")
    return out or ["unusual combination of features"]


def _write_alerts(con, settings: Settings, alerts: list[dict]) -> None:
    con.execute("""
        CREATE OR REPLACE TEMP TABLE new_alerts (
            alert_id VARCHAR, account_id VARCHAR, alert_date DATE, score DOUBLE,
            trigger_event_id VARCHAR, trigger_ts TIMESTAMP, event_ids VARCHAR[],
            signals VARCHAR[])
    """)
    con.executemany("INSERT INTO new_alerts VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                    [list(a.values()) for a in alerts])
    con.execute(f"COPY (SELECT * FROM new_alerts ORDER BY score DESC) "
                f"TO {db.sql_path(settings.alerts_path)} (FORMAT parquet)")
