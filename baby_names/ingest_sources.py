"""Load tracked source files into the local DuckDB database for dbt."""

from __future__ import annotations

import os
from pathlib import Path

import duckdb

PROJECT_DIR = Path(__file__).resolve().parent
REPO_ROOT = PROJECT_DIR.parent
DATA_DIR = REPO_ROOT / "data"

CSV_SOURCES: tuple[tuple[str, str], ...] = (
    ("total_state_births", "births.csv"),
    ("state_baby_names", "baby-names-by-state.csv"),
    ("state_abbreviation_lookup", "states.csv"),
    ("state_geography", "GEOINFO2023.GEOINFO-Data.csv"),
    ("state_educational_attainment", "ACSST5Y2022.S1501-Data.csv"),
    ("state_demographics", "DECENNIALCD1182020.P9-Data.csv"),
)
OLD_TESTAMENT_SOURCE = "old-testament.txt"


def database_path() -> Path:
    """Resolve the same database path used by the dbt profile."""
    configured_path = os.environ.get("DBT_DUCKDB_PATH")
    if configured_path is None:
        return (DATA_DIR / "baby_names.db").resolve()

    path = Path(configured_path).expanduser()
    if not path.is_absolute():
        path = PROJECT_DIR / path
    return path.resolve()


def row_count(connection: duckdb.DuckDBPyConnection, table_name: str) -> int:
    result = connection.execute(f"SELECT count(*) FROM {table_name}").fetchone()
    if result is None:
        raise RuntimeError(f"Could not count rows in {table_name}")
    return int(result[0])


def main() -> None:
    source_paths = [
        (table_name, DATA_DIR / filename)
        for table_name, filename in CSV_SOURCES
    ]
    old_testament_path = DATA_DIR / OLD_TESTAMENT_SOURCE
    missing_paths = [
        path for _, path in source_paths if not path.is_file()
    ]
    if not old_testament_path.is_file():
        missing_paths.append(old_testament_path)
    if missing_paths:
        missing_list = "\n".join(f"- {path}" for path in missing_paths)
        raise FileNotFoundError(f"Required source files are missing:\n{missing_list}")

    output_path = database_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    connection = duckdb.connect(str(output_path))
    try:
        for table_name, source_path in source_paths:
            connection.execute(
                f"""
                CREATE OR REPLACE TABLE {table_name} AS
                SELECT * FROM read_csv_auto(
                    ?,
                    header = TRUE,
                    normalize_names = TRUE
                )
                """,
                [str(source_path)],
            )
            count = row_count(connection, table_name)
            if count == 0:
                raise RuntimeError(
                    f"Source table {table_name} loaded zero rows from {source_path}"
                )
            print(f"Loaded {table_name}: {count:,} rows")

        connection.execute(
            """
            CREATE OR REPLACE TABLE old_testament_names AS
            SELECT * FROM read_csv(
                ?,
                header = FALSE,
                columns = {'Name': 'VARCHAR'}
            )
            """,
            [str(old_testament_path)],
        )
        count = row_count(connection, "old_testament_names")
        if count == 0:
            raise RuntimeError(
                f"Source table old_testament_names loaded zero rows "
                f"from {old_testament_path}"
            )
        print(f"Loaded old_testament_names: {count:,} rows")
    finally:
        connection.close()

    print(f"Raw source tables are ready in {output_path}")


if __name__ == "__main__":
    main()
