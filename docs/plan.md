# Portfolio Project Plan

## North-star goal

Build a portfolio-ready baby-names analytics project that demonstrates end-to-end data modeling, a reproducible data pipeline, meaningful data-quality controls, an analytics-ready semantic contract for self-service and AI-assisted analysis, useful visualizations that reviewers can access publicly at no cost, and disciplined Git version control. A potential employer should be able to clone the repository, run the project locally by following concise instructions, and quickly inspect the outputs and evidence of the skills being showcased.

## Scope and design principles

- Start with the existing baby-name, state-birth, state mapping, and U.S. Census datasets. Expand the subject area only after this scope works end-to-end.
- Use DuckDB and dbt as the local analytical stack unless validation reveals a concrete blocker.
- Make ingestion, transformations, tests, and generated visual outputs reproducible from tracked files. The local DuckDB database must not be a required input.
- Treat metric definitions and gold models as the semantic contract. Visualizations are a presentation layer, not a substitute for that contract.
- Prefer static interactive visualizations published from a public GitHub repository through GitHub Pages, with README screenshots as a durable fallback.
- Document data provenance, temporal coverage, limitations, and Census vintage differences wherever they affect interpretation.
- Make the project approachable to a reviewer: use a fresh-clone local workflow, minimize setup friction, and clearly signpost the models, tests, semantic definitions, and visual outputs that demonstrate the intended skills.
- Demonstrate Git fluency with focused commits, descriptive messages, topic branches, pull requests where available, reviewable diffs, and a clean, intentional history. Track project documentation; exclude local databases, credentials, logs, and generated build artifacts.
- Complete and verify each phase before starting dependent work. Record evidence and decisions in [checkpoints.md](./checkpoints.md).

## Baseline review

- The project has bronze and silver dbt SQL, CSV/text inputs, a DuckDB profile, and a notebook that currently loads raw tables manually.
- `dbt parse` succeeds in the reviewed environment (dbt-core 1.8.5, DuckDB adapter 1.8.3), but parsing alone does not demonstrate a reproducible end-to-end build.
- At initial review, the local database showed `silver_birth_names` contained zero rows. The model joined state totals on full state names, while those totals use state abbreviations.
- Phase 1 validation identified 4,264 raw baby-name rows with non-breaking-space names and nonnumeric `NA` counts. Keep them in the raw layer, but exclude them from the numeric name-level fact.
- At initial review, `dbt_project.yml` contained incomplete materialization entries and raw relations were not loaded through a documented, clean-checkout workflow.
- At initial review, gold models, dbt model/source YAML, data-quality tests, semantic definitions, visualizations, and project-specific setup documentation were absent or unfinished.
- Baby-name rows cover 1960-2008; state-birth totals cover 1981-2006. Census datasets use 2020, 2022, and 2023 vintages.

## Confirmed project direction

- **Analysis focus:** state demographic and educational context, with one supporting baby-name trend chart to keep the project anchored in its subject area.
- **Ingestion:** a small, idempotent Python/DuckDB script loads tracked source files. dbt seeds may be used for small project-owned mappings.
- **Semantic contract:** documented gold models, measures, dimensions, and example SQL/prompts. Add native dbt semantic models only if validated with the selected versions.
- **Visualization:** static interactive visuals published through GitHub Pages, plus screenshots in the README. No paid license, private credentials, or running database should be required by reviewers.
- **Version-control platform:** solo development on a free personal GitHub account; use branches and pull requests as a disciplined workflow, without requiring an independent reviewer.
- **Interpretation:** Census measures are descriptive state-level snapshots, not contemporaneous causes of name patterns from earlier years.

## Phases and acceptance gates

### Phase 0 - Confirm the project contract

**Status:** Complete.

**Gate:** Scope, analysis focus, ingestion approach, semantic contract, and visualization direction are recorded; no paid service or required hosted database is introduced.

### Phase 1 - Make the pipeline reproducible and correct

**Status:** Complete.

**Purpose:** Ensure a clean checkout can load source data and build the project.

**Work:**
- Implement the selected idempotent Python/DuckDB ingestion step for tracked source files; use dbt seeds only for small project-owned mappings if needed.
- Fix the state-key mismatch in `silver_birth_names`, explicitly exclude unusable name/count rows from the analytic fact while preserving raw records, and verify valid nonzero results for the overlapping time period.
- Complete dbt materialization configuration and clarify project-relative paths and supported dependency versions.
- Prove that the documented setup/build works from source inputs without relying on the local DuckDB database.

**Gate:** A documented clean setup builds all intended models; no model silently has zero rows when source coverage predicts matches.

### Phase 2 - Establish data quality and model documentation

**Purpose:** Make correctness visible and prevent regressions.

**Work:**
- Add dbt YAML documentation for sources/models, grains, columns, source provenance, and known limitations.
- Add focused tests for required values, keys, state/sex domains, relationships, time coverage, and calculations.
- Add explicit checks for row counts and denominator/percentage behavior across the valid overlap.
- Record data vintages and expected source-year coverage; distinguish failing tests from documented source limitations.

**Gate:** A fresh build passes the intended `dbt test` suite, and documentation explains each tested contract and known caveat.

### Phase 3 - Build gold marts and the semantic contract

**Purpose:** Give analysts a stable, understandable interface for self-service and AI-assisted use.

**Work:**
- Define fact and dimension grains and model stable, reviewer-friendly gold relations.
- Include useful measures such as annual name counts, share within state/year/sex, rank/trend, and state context only where supported by source coverage.
- Define metric names, descriptions, dimensions, and aggregation behavior; prevent double-counting across different grains.
- Use dbt semantic models/metrics only if they work with the selected dbt version and DuckDB workflow. Otherwise, make the gold-model contract explicit and portable.
- Add example analytical questions and queries without requiring an external paid AI service.

**Gate:** Gold models build and test successfully; every metric has a clear grain, definition, valid dimensions, and caveats; example queries return interpretable results.

### Phase 4 - Create and publish no-cost visualizations

**Purpose:** Let portfolio reviewers see the project's analytical value quickly.

**Work:**
- Select a small, coherent set of charts tied directly to tested gold metrics.
- Generate static interactive HTML and screenshots from built outputs; do not require reviewers to install dbt or connect to a live database.
- Publish public static artifacts through GitHub Pages if repository/account settings permit; embed screenshots and direct links from the README.
- Test accessibility in a signed-out browser and retain screenshots as a fallback.

**Gate:** Reviewers can open the visualization or view screenshots without paid access, private credentials, or running services; charts have clear labels, definitions, and source caveats.

### Phase 5 - Package, verify, and hand off

**Purpose:** Make the project self-explanatory and easy to evaluate.

**Work:**
- Expand the README with the project story, architecture/data flow, data sources and attribution, setup/build/test instructions, model layers, semantic definitions, and visualization links/screenshots.
- Add a concise diagram and explain trade-offs, time coverage, and Census vintages.
- Run the clean build, tests, docs generation, and visualization generation from the documented workflow.
- Verify the full workflow from a fresh clone on a local machine, with concise prerequisites and copyable commands; remove generated artifacts that should not be committed and document what is intentionally published.
- Make the showcased skills easy to observe through clear model organization, quality-test results, semantic definitions, example analysis, and directly viewable charts/screenshots.
- Use a solo-friendly branch/PR workflow with focused commits and clear descriptions of intent, validation, and trade-offs. Do not configure required approvals that the sole maintainer cannot provide; keep generated and machine-specific files out of committed history.

**Gate:** A potential employer can clone the repository, follow the local setup/build/test steps, understand the problem, inspect quality evidence and semantic outputs, view the portfolio charts from the README, and review a clear Git history demonstrating deliberate version-control practices. No private credentials, paid services, or separately hosted database are required.

## GitHub Free solo-repository setup

These are recommended steps for a personal GitHub Free account and a solo-maintained portfolio. GitHub Free provides the full feature set for public repositories, while private repositories have a more limited feature set. GitHub changes its UI over time; use the linked official docs if a setting is named differently. If a protection option is unavailable while the repository is private, do not upgrade just for this project: use the branch/PR habits below and enable it after the public portfolio is ready.

1. **Secure the account.** In your GitHub profile, open **Settings > Password and authentication** and enable two-factor authentication. Prefer a passkey/security key or authenticator app; store recovery codes somewhere safe and offline.
2. **Review content before public release.** Keep the repository private during development if desired. Before switching it to public, inspect all tracked files and Git history, including notebook outputs, for credentials, personal machine paths, local database files, restricted data, and missing data attribution. If a credential was ever committed, revoke/rotate it; deleting it from the latest version is not enough.
3. **Keep local artifacts out of Git.** Add explicit root `.gitignore` entries for virtual environments, `.env` files, DuckDB databases, dbt `target/`, logs, and generated visualization outputs unless a specific output is intentionally part of the portfolio. Keep `docs/plan.md` and `docs/checkpoints.md` tracked. `.gitignore` is hygiene, not a secret scanner.
4. **Protect the default branch.** After confirming the default branch is `main` and the repository is public, open **Repository Settings > Branches > Add branch protection rule**. Target `main`; require changes to arrive through a pull request; leave force pushes and deletion disabled. Do not require approvals for a solo project. Admins may be able to bypass some protections, so follow the PR workflow consistently. Add required CI status checks only after a stable CI workflow exists. Use a classic branch protection rule if rulesets are not offered on the account.
5. **Use a repeatable solo Git workflow.** Name topic branches `<type>/<short-kebab-case-topic>`, using lowercase prefixes such as `feat/`, `fix/`, `docs/`, `test/`, `refactor/`, or `chore/` (for example, `feat/gold-state-demographics` or `fix/birth-name-state-join`). For each coherent change, create a topic branch, make focused descriptive commits, push the branch, open a PR to `main`, review the diff and test results, then merge it. Record the purpose and validation in the PR description. A self-review is useful; do not fabricate external review or require an approval from yourself.
6. **Enable dependency alerts.** Open **Repository Settings > Code security and analysis** and enable the dependency graph, Dependabot alerts, and Dependabot security updates where offered. Add version-update configuration later if the project needs routine update PRs.
7. **Check secret protection.** For public repositories, GitHub documents secret-scanning alerts and push protection as available by default on supported patterns. Check **Settings > Code security and analysis** and your personal push-protection setting; keep protection enabled. Private-repository coverage can require a paid security product, so do not depend on it for this free setup.
8. **Set safe Actions defaults when CI or Pages deployment is added.** In **Repository Settings > Actions > General**, set the default `GITHUB_TOKEN` permission to read-only. In workflow YAML, grant only the needed permissions at job level. Pin third-party actions to full commit SHAs and review their sources. A Pages deploy job may need `pages: write` and `id-token: write`; keep those permissions confined to that job. This project’s static publishing should not need repository secrets.
9. **Publish deliberately.** Once the project is ready for reviewers, set repository visibility to public if appropriate, enable GitHub Pages from the intended static output (available for public repositories on GitHub Free), and test the README/chart links while signed out. Keep data sources/licensing and the generated-versus-source distinction clear.

Official references: [GitHub Free plan](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), [2FA setup](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication), [branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [GitHub security features by plan](https://docs.github.com/en/code-security/getting-started/github-security-features), [push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection), [GITHUB_TOKEN permissions](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token#permissions-for-the-github_token), and [Dependabot alerts](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-alerts).

## Risks to manage

- State and year key harmonization is a known correctness blocker; do not model derived metrics until fixed and tested.
- Joins between baby-name counts and total births must use a consistent grain and explicit coverage; state totals cover fewer years than name observations.
- Census demographic, education, and geography measures have different reference periods. Do not imply they describe contemporaneous conditions for every name year.
- dbt semantic-layer support may not fit the installed DuckDB/dbt versions. Validate before upgrading or adding external services.
- GitHub Pages supports static deliverables, not live SQL or an always-current database. Keep generated charts deterministic and explain refresh steps.
- Publish only intended project data and outputs; do not expose credentials or local machine paths.
