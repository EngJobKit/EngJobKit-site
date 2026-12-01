"""DuckDB connections and the views every module queries.

The data lives in Parquet files, not in a database file: DuckDB is the query engine, and any
other engine (Spark, Polars, Trino) could read the same files. Each connection is in-memory
and cheap, and gets the same views and SQL macros.
"""

from __future__ import annotations

from pathlib import Path

import duckdb

from .config import Settings

# Distance between two points on Earth, in km (the haversine formula). Used for "impossible
# travel": two logins whose distance over time is faster than an airliner.
MACROS = """
CREATE OR REPLACE MACRO km_between(lat1, lon1, lat2, lon2) AS
    2 * 6371 * asin(sqrt(
        pow(sin(radians(lat2 - lat1) / 2), 2)
        + cos(radians(lat1)) * cos(radians(lat2)) * pow(sin(radians(lon2 - lon1) / 2), 2)
    ));
"""


def sql_path(path: Path) -> str:
    """A path as a SQL string literal (forward slashes, quotes escaped)."""
    return "'" + path.as_posix().replace("'", "''") + "'"


def connect(settings: Settings) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    spill = settings.data_dir / "tmp"
    spill.mkdir(parents=True, exist_ok=True)
    con.execute(f"SET memory_limit = '{settings.duckdb_memory_limit}'")
    con.execute(f"SET threads = {int(settings.duckdb_threads)}")
    con.execute(f"SET temp_directory = {sql_path(spill)}")
    # Keep row order stable where a query relies on it (writing sorted Parquet files).
    con.execute("SET preserve_insertion_order = true")
    con.execute(MACROS)
    _register_views(con, settings)
    return con


def _register_views(con: duckdb.DuckDBPyConnection, settings: Settings) -> None:
    """Views over whichever datasets exist yet, so a step can run before later ones have."""
    if any(settings.events_dir.glob("*/*.parquet")):
        # hive_partitioning turns the event_date=2026-11-03 folder names into a column, and a
        # filter on event_date skips whole folders without opening them (partition pruning).
        con.execute(f"""
            CREATE OR REPLACE VIEW events AS
            SELECT * FROM read_parquet({sql_path(settings.events_dir / "*" / "*.parquet")},
                                       hive_partitioning = true)
        """)
    if any(settings.features_dir.glob("*/*.parquet")):
        con.execute(f"""
            CREATE OR REPLACE VIEW features AS
            SELECT * FROM read_parquet({sql_path(settings.features_dir / "*" / "*.parquet")},
                                       hive_partitioning = true)
        """)
    tables = {
        "accounts": settings.lake_dir / "accounts.parquet",
        "ua_labels": settings.ua_labels_path,
        "alerts": settings.alerts_path,
        "labels": settings.truth_dir / "labels.parquet",
        "incidents": settings.truth_dir / "incidents.parquet",
    }
    for name, path in tables.items():
        if path.is_file():
            con.execute(f"CREATE OR REPLACE VIEW {name} AS SELECT * FROM {sql_path(path)}")


def rows(con: duckdb.DuckDBPyConnection, sql: str, params: list | None = None) -> list[dict]:
    """A query's rows as dicts, for tool results and JSON."""
    cur = con.execute(sql, params or [])
    names = [d[0] for d in cur.description]
    return [dict(zip(names, row, strict=True)) for row in cur.fetchall()]
