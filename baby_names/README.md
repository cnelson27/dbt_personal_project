# Baby Names dbt Project

This dbt project uses DuckDB to transform the tracked source files in the repository's `data/` directory. The local database is generated during setup and is not required in the repository.

## Requirements

- Python 3.11
- PowerShell on Windows, or a terminal on macOS/Linux

## Run locally

From the repository root, enter the dbt project directory and create a virtual environment.

### Windows PowerShell

```powershell
Set-Location baby_names
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If the Python launcher is not on `PATH`, run the same `-m venv .venv` command with the full path to your Python 3.11 `python.exe`.

### macOS/Linux

```bash
cd baby_names
python3.11 -m venv .venv
source .venv/bin/activate
```

Then, on either platform:

```text
python -m pip install -r requirements.txt
python ingest_sources.py
dbt debug --profiles-dir .
dbt build --profiles-dir .
```

The ingestion script reads source files from `../data/` and creates or replaces the raw DuckDB tables. `dbt build` then builds the bronze and silver models. Run these commands from `baby_names/`, where `profiles.yml` is located.

By default, the generated database is `../data/baby_names.db`. To use another database, set `DBT_DUCKDB_PATH` before running both ingestion and dbt. For example, from `baby_names/` in PowerShell:

```powershell
$env:DBT_DUCKDB_PATH = "target\local.duckdb"
python ingest_sources.py
dbt build --profiles-dir .
```

The profile and ingestion script resolve a relative `DBT_DUCKDB_PATH` from this project directory. The `target/` directory is ignored by Git.

## Data coverage

Baby-name observations span 1960-2008. State birth totals span 1981-2006, so percentage-of-birth metrics only have matching denominator data within that overlap. Census datasets represent different reference periods; see the root project documentation before interpreting them alongside name trends.

The raw baby-name source includes rows with a non-breaking-space name and a nonnumeric `NA` count. Ingestion preserves these source rows; `silver_birth_names` excludes rows whose normalized name is blank or whose count cannot be parsed as an integer, because they cannot support a name-level count or percentage.
