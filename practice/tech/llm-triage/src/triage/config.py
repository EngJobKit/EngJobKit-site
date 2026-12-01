"""Paths and settings in one place.

Every module takes a Settings rather than reading globals, so the tests can point the same code
at a temporary folder, and the CLI can point it at ./data. Environment variables override the
defaults, which is how a deployed job would be configured.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Settings:
    data_dir: Path = PROJECT_ROOT / "data"
    knowledge_dir: Path = PROJECT_ROOT / "knowledge"
    evals_dir: Path = PROJECT_ROOT / "evals"

    # The models. Opus is the default for both; the labeler is a bulk, simple task, which is
    # where a smaller model is worth testing against the eval (see the page's model section).
    agent_model: str = "claude-opus-5-5"
    labeler_model: str = "claude-opus-5-5"

    # DuckDB limits. Past memory_limit it spills to temp files instead of failing, which is
    # what lets one machine process more data than fits in RAM.
    duckdb_memory_limit: str = "2GB"
    duckdb_threads: int = field(default_factory=lambda: os.cpu_count() or 4)

    # Feature windows. History older than the lookback is ignored, and the first warm-up days
    # of data only build history: their "new device" and "new country" flags would be wrong,
    # since every device looks new on the first day of data.
    lookback_days: int = 7
    warmup_days: int = 7

    @property
    def raw_dir(self) -> Path:
        return self.data_dir / "raw"

    @property
    def lake_dir(self) -> Path:
        return self.data_dir / "lake"

    @property
    def events_dir(self) -> Path:
        return self.lake_dir / "events"

    @property
    def features_dir(self) -> Path:
        return self.lake_dir / "features"

    @property
    def truth_dir(self) -> Path:
        """Ground truth from the generator. Only training and evals read it, never features."""
        return self.data_dir / "truth"

    @property
    def ua_labels_path(self) -> Path:
        return self.lake_dir / "ua_labels.parquet"

    @property
    def model_path(self) -> Path:
        return self.data_dir / "model.pkl"

    @property
    def alerts_path(self) -> Path:
        return self.data_dir / "alerts.parquet"

    @property
    def traces_dir(self) -> Path:
        return self.data_dir / "traces"

    @property
    def reviews_path(self) -> Path:
        return self.data_dir / "reviews.jsonl"


def load() -> Settings:
    """Settings for the CLI: the defaults, with TRIAGE_* environment variables on top."""
    env = os.environ
    defaults = Settings()
    return Settings(
        data_dir=Path(env.get("TRIAGE_DATA_DIR", defaults.data_dir)),
        agent_model=env.get("TRIAGE_AGENT_MODEL", defaults.agent_model),
        labeler_model=env.get("TRIAGE_LABELER_MODEL", defaults.labeler_model),
        duckdb_memory_limit=env.get("TRIAGE_DUCKDB_MEMORY", defaults.duckdb_memory_limit),
    )
