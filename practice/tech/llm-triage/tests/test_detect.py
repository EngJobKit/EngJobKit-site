"""The risk model: trained on the past, graded on days it never saw, and only those days
become the alert queue."""

from __future__ import annotations

import pickle
from datetime import timedelta

import numpy as np

from triage import db, detect


def test_the_model_beats_the_rules(built):
    report = detect.train(built)
    assert report.test_positives > 0
    assert report.average_precision > report.rules_average_precision
    assert report.recall >= 0.5


def test_training_is_repeatable(built):
    assert detect.train(built) == detect.train(built)


def test_the_split_is_by_time(built):
    saved = pickle.loads(built.model_path.read_bytes())
    report = saved["report"]
    con = db.connect(built)
    days = [d for (d,) in con.execute(
        "SELECT DISTINCT event_date FROM features ORDER BY 1").fetchall()]
    assert saved["live_from"] == days[-report.test_days]  # the last days, not a random sample
    assert saved["live_from"] - timedelta(days=1) in days  # trained up to the day before


def test_alerts_come_only_from_the_live_period(built):
    saved = pickle.loads(built.model_path.read_bytes())
    alerts = db.rows(db.connect(built), "SELECT * FROM alerts")
    assert alerts
    assert all(a["alert_date"] >= saved["live_from"] for a in alerts)
    assert len({a["alert_id"] for a in alerts}) == len(alerts)
    assert all(a["signals"] for a in alerts)  # every alert says why


def test_alert_ids_are_stable(built):
    first = {a["alert_id"] for a in db.rows(db.connect(built), "SELECT alert_id FROM alerts")}
    detect.score(built)
    again = {a["alert_id"] for a in db.rows(db.connect(built), "SELECT alert_id FROM alerts")}
    assert first == again


def test_signals_read_as_sentences():
    row = dict.fromkeys(detect.FEATURES, np.ma.masked) | {
        "kmh_from_prev_login": 6000.0, "km_from_prev_login": 6000.0, "is_hosting": True,
        "event_type": "login_success"}
    text = " ".join(detect.signals(row))
    assert "km/h" in text and "hosting" in text
