# Baby Names Analytics

An in-progress dbt and DuckDB portfolio project exploring baby-name patterns alongside U.S. state demographic and educational context.

The project is designed to demonstrate reproducible data engineering, data quality, dimensional modeling, semantic definitions, Git version control, and no-cost public visualizations.

## Run locally

Requires Python 3.11. Detailed Windows and macOS/Linux instructions are in [baby_names/README.md](./baby_names/README.md).

Quick start from the repository root:

```text
cd baby_names
python -m venv .venv
```

Activate the virtual environment for your shell, then run:

```text
python -m pip install -r requirements.txt
python ingest_sources.py
dbt build --profiles-dir .
```

The pipeline uses tracked files under `data/` and creates a local DuckDB database. The database, virtual environment, dbt build output, and logs are not committed.

## Project roadmap

- [Implementation plan](./docs/plan.md)
- [Phase checkpoints](./docs/checkpoints.md)
