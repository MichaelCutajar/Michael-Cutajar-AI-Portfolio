# 03 · CrazyGames Scout *(Published Software Case Study)*

> **Original Public Repository (Source of Truth):** **[github.com/MichaelCutajar/CrazyGames-Scrapper](https://github.com/MichaelCutajar/CrazyGames-Scrapper)** *(v0.4 · commit `38a3a0d` · 6 Aug 2026)*  
> Code is intentionally **not** duplicated here so original commit history, authorship, and test files remain intact in the primary repository.

## Project Objective & Human Direction
On 5 August 2026 (`H07`), I specified a **no-dashboard, LLM-operated research scout** structured like an 8-role review council rather than a static web UI, and on 6 August (`H08–H09`) requested a pre-cutoff historical evaluation across 10–20 older games before authorising publication to GitHub. Codex implemented the Python CLI, MCP server, 11-table SQLite schema, scoring heuristics, and test suite under those specifications.

![CrazyGames Scout Inspected Code Architecture](../assets/scout_architecture.png)

## Key Verified Facts
- **Software Verification (`REPRODUCED`):** Isolated offline pytest rerun on commit `38a3a0d` passed **64 / 64 tests** (schema integrity, MCP structured submission validation, opportunity scoring, and stress ranking).
- **Governance Controls:** Explicit search-plan confirmation token (`service.py`), allowlisted search metadata, disabled unapproved CrazyGames scraping, and partial unique SQLite indexes guarding validated decisions.
- **Honest QA Discipline:** The archived 15-game ordinal benchmark (`js13k_2023_proxy_v1`) yielded an independently recalculated mean Ranked Probability Score of **`0.148040`** vs **`0.222222`** (metadata-only & uniform baselines), yet the committed report explicitly ruled it **`INVALID_BENCHMARK`** due to four methodological defects rather than over-claiming predictive power.

![CrazyGames Scout Ordinal RPS Recalculation and Invalidation](../assets/scout_rps_audit.png)

## Deeper Documentation & Interactive Charts
- **[11-Table Schema, Scoring & Stress Logic (`M11`, `M15`)](docs/schema-and-scoring.md)**
- **[Benchmark Invalidation Audit & Exact Permutation Test (`M12`)](docs/benchmark-invalidation-audit.md)**
- Interactive Plotly charts: [`V39 Workflow`](../docs/charts/v39-scout-workflow.html) · [`V40 Ordinal RPS`](../docs/charts/v40-scout-benchmark.html)
