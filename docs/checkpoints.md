# Project Checkpoints

This file tracks verified project progress against the design in [plan.md](./plan.md). Update a phase only after its acceptance gate has been checked. Keep entries factual and concise so this file remains useful both for development continuity and portfolio review.

## Persistent design goal

Build a portfolio-ready baby-names analytics project that demonstrates:

1. Reproducible data ingestion and dbt modeling.
2. Robust, explainable data-quality checks.
3. A documented semantic contract suitable for self-service and AI-assisted analysis.
4. Useful public visualizations and screenshots that require no paid tools or services.
5. A low-friction reviewer experience: a potential employer can clone the repository, run it locally from clear instructions, and quickly observe the project's outputs and showcased skills.
6. Disciplined Git version control demonstrated through focused commits, topic branches, pull requests, reviewable diffs, and an intentional history.

Keep the current baby-name and U.S. state/Census data in scope until the project works end-to-end. Prefer local DuckDB/dbt development and static public artifacts. Reviewers should not need paid access, private credentials, or a separately hosted database.

## Current status

- **Project stage:** Phase 1 passed; the existing local DuckDB database remains preserved, and pipeline validation used isolated databases under the ignored `baby_names/target/` directory.
- **Analysis focus:** State demographic/education context, supported by one baby-name trend baseline.
- **Ingestion direction:** Idempotent Python/DuckDB script for source files; dbt seeds only for small project-owned mappings if needed.
- **Semantic direction:** Portable documented gold-model contract; native dbt semantic models only if validated with the selected versions.
- **Visualization direction:** GitHub Pages static interactive output and README screenshots.
- **Version-control direction:** Solo workflow on a free personal GitHub account. Keep documentation and source files tracked; use focused topic branches, descriptive commits, and self-reviewed pull requests with validation evidence. Exclude credentials, local databases, logs, and generated artifacts.
- **GitHub safety direction:** Use account 2FA, classic `main` branch protection on the public repository, Dependabot features, public-repository secret scanning/push protection, and least-privilege Actions permissions. No paid GitHub plan or required external approver is assumed. See the step-by-step checklist in [plan.md](./plan.md).

## Baseline findings

- At initial review, the local DuckDB showed `silver_birth_names` had zero rows because the model joined state totals on full state names while state totals use abbreviations.
- Phase 1 validation found 4,264 raw baby-name rows with a non-breaking-space name and `NA` count. These remain in the bronze/raw layer and are excluded from the analytic silver fact because they have neither a usable name nor a numeric count.
- At initial review, project configuration had incomplete materialization entries and raw input loading was notebook-driven rather than a repeatable clean-checkout workflow.
- Tracked source coverage differs: baby-name data spans 1960-2008; state-birth totals span 1981-2006.
- Census inputs represent 2020 decennial data, 2022 ACS 5-year estimates, and 2023 geography.
- At initial review, gold models, dbt YAML documentation/tests, semantic definitions, visualizations, and project-specific README instructions were not yet in place.
- At baseline, `dbt parse` succeeded in the reviewed environment (dbt-core 1.8.5 and DuckDB adapter 1.8.3), but a complete build had not yet been verified from a clean setup.

## Phase gates

| Phase | Acceptance gate | Status | Evidence / notes |
|---|---|---|---|
| 0 - Confirm project contract | Scope, analysis focus, ingestion, semantic, and visualization directions recorded | **Passed** | Existing datasets; state-context focus plus one name-trend baseline; Python/DuckDB ingestion; portable semantic contract; GitHub Pages + screenshots. |
| 1 - Reproducible pipeline | Clean setup builds intended models from tracked sources; silver birth-name model has valid rows | **Passed** | Isolated relative-path database `baby_names/target/phase1-final-validation.duckdb`; ingestion loaded all seven sources; `dbt debug` passed; `dbt build` passed 10/10 models with 0 warnings/errors. A fresh Python 3.11.9 virtual environment installed `requirements.txt`, then independently passed ingestion, `dbt debug`, and 10/10 model builds. Runtime query returned 264,370 silver birth-name rows for 1981-2006 across 50 state abbreviations; percentages were finite and within 0.00118-0.09145, with zero null/blank names, null counts, null percentages, or out-of-range values; `silver_states` returned 51 rows. All 4,264 unusable source rows remain in bronze and are filtered from the silver fact. Re-running ingestion twice after views existed succeeded. The existing `data/baby_names.db` was not used. |
| 2 - Quality and documentation | Fresh build passes focused tests; provenance, grains, and limitations are documented | Not started | No dbt model/source YAML or tests found in baseline review. |
| 3 - Gold marts and semantic contract | Tested metrics have explicit grains/definitions; example analytical queries work | Not started | Gold directory is empty; validate native dbt semantic support before choosing implementation. |
| 4 - Free public visualizations | Charts/screenshots are understandable and publicly accessible without paid access or services | Not started | Default: static HTML + screenshots, publish with GitHub Pages if enabled. |
| 5 - Portfolio handoff | README explains the project and skills; a potential employer can clone it, run it locally, inspect outputs, and see deliberate Git practices | Not started | Root README now has an overview and quick start; expand it with the complete project narrative, portfolio outputs, semantic examples, and Git workflow evidence. Fresh-clone reviewer usability still needs final verification. |

## Checkpoint update template

For each completed or blocked phase, append an entry containing:

- **Phase and status:** in progress / passed / blocked.
- **Changes:** concise list of files or components changed.
- **Verification:** exact commands and observed results for the phase gate.
- **Decisions:** design choices and rationale.
- **Risks/blockers:** unresolved issues; do not hide failed checks.
- **Next step:** the next safe action.

If implementation changes project scope or design, update [plan.md](./plan.md) before proceeding. Never mark a phase complete until its acceptance gate is verified.

## Next step

Begin Phase 2: add dbt source/model documentation and focused data-quality tests for the verified grains, keys, domains, coverage, and calculations.
