# Build-Your-Own Persistent AI Knowledge Infrastructure — Complete Guide

A practical, reproducible engineering manual for turning stateless AI coding and research sessions into a durable, verifiable local knowledge system using **Python standard library + SQLite FTS5 + Obsidian + MCP** (zero local AI model weights or paid vector databases required).

- **Prerequisites:** Python `3.10+` built with SQLite **FTS5 support enabled** (`SQLITE_ENABLE_FTS5`, included in standard CPython distributions; zero `pip install` dependencies). Verify your local Python build in one command:
  ```bash
  python -c "import sqlite3; c=sqlite3.connect(':memory:'); c.execute('CREATE VIRTUAL TABLE t USING fts5(x)'); print('FTS5 OK')"
  ```
- **Attribution:** Architecture, requirements, failure-logging rules, and verification gates were directed by Michael Cutajar; Python scripts, tests, and documentation were implemented by AI coding agents under Michael's direction, specifications, and review.

## Chapters

1. **[Part 1 · Stateless AI Failure Modes, Architecture & SQLite FTS5 / BM25](01-architecture-and-sqlite-fts5.md)** — Why stateless sessions fail, 4-layer stack diagram, BM25 ranking mechanics, and honest trade-offs vs embeddings & vector DBs.
2. **[Part 2 · Designing Canonical Records, Failure Guards & Promotion Gates](02-canonical-records-and-gates.md)** — Production 10-field & research 20-field JSON schemas, linked `FAILED → VERIFIED` records, and domain-separated approval gates.
3. **[Part 3 · Building From Scratch, Obsidian Sync & Cross-Agent Recovery](03-build-from-scratch-and-obsidian.md)** — Folder blueprint, runnable CLI walkthrough (`init`, `stats`, `search`, `show`, `export-md`), Obsidian graph links, and cross-agent handoff briefs.
4. **[Part 4 · Specialist Skill Routing & MCP Integration](04-skill-routing-and-mcp-integration.md)** — Deterministic skill routing (`PRACTICALLY_VERIFIED` vs `HELD_PENDING_GATE`), executable JSON-RPC 2.0 `stdio` MCP server demo, and client config template.
5. **[Part 5 · Testing, Troubleshooting, Security, Backups & Scaling](05-testing-security-and-scaling.md)** — Automated `unittest` + GitHub Actions CI, common FTS5/UTF-8/WAL pitfalls, read-only security, safe backups, and scaling thresholds.

## Verify Locally in 5 Seconds

```bash
python -m unittest discover -s 01-persistent-ai-knowledge-infrastructure/sample-vault -p "test_*.py" -v
```
