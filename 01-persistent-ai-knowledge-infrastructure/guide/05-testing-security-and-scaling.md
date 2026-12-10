# Part 5 · Testing, Troubleshooting, Security, Backups & Scaling

> **Implementation Scope Tag:** Automated `unittest` suites, read-only SQLite URI mode, redaction regex scanning, and GitHub Actions CI are `IMPLEMENTED`. Multi-user server deployments, Postgres `pgvector`, and signed external webhooks are explicitly marked `PROPOSED EXTENSION`.

---

## 1. Automated Verification & GitHub Actions CI

A knowledge vault that silently breaks on malformed queries or stale schemas creates false confidence. Every build of our sample vault runs an isolated standard-library `unittest` suite ([`sample-vault/test_sample_vault.py`](../sample-vault/test_sample_vault.py)) verifying:

1. **Deterministic Index Rebuild:** Rebuilding SQLite FTS5 from canonical JSON produces exact record counts (`6/6`).
2. **BM25 Ranking & Status Filtering:** `FAILED` queries prioritise logged defects (`v5-low-texel-palette-atlas-blur-failure`); verified queries surface domain standards (`kr-018-flat-2d-heatmap-for-static-print`).
3. **Malformed Query Resilience:** Special FTS5 characters (`"0.64x - (broken): [test] * AND NOT"`) are sanitised cleanly without raising `sqlite3.OperationalError`.
4. **Obsidian Markdown Export:** YAML frontmatter and `[[related_id]]` wikilinks render accurately to a temporary directory.
5. **Skill Router Isolation:** Domain tasks retrieve scoped skills and flag `HELD_PENDING_GATE` skills honestly.
6. **End-to-End MCP `stdio` JSON-RPC:** Spawns `sample_mcp_server.py` as a real subprocess and verifies `initialize`, `tools/list`, and `tools/call` responses.

Run the entire suite locally with zero third-party installs:

```bash
python -m unittest discover -s 01-persistent-ai-knowledge-infrastructure/sample-vault -p "test_*.py" -v
```

The exact same test suite runs automatically on every push and pull request via [`.github/workflows/verify-knowledge-examples.yml`](../../.github/workflows/verify-knowledge-examples.yml) across Python `3.11` and `3.12`.

---

## 2. Common Troubleshooting Pitfalls

| Symptom | Root Cause | Concrete Fix |
| :--- | :--- | :--- |
| `sqlite3.OperationalError: fts5: syntax error near "-"` | Passing raw user text containing hyphens (`v5-atlas`), colons, or quotes directly into `MATCH ?`. | Tokenise with `re.findall(r"[A-Za-z0-9_]+", query)` and wrap each token in double quotes joined by `OR`. |
| `UnicodeEncodeError` on Windows consoles | Windows legacy codepage (`cp1252`) fails on arrows (`→`), Greek letters (`ρ`), or em-dashes (`—`). | Set `PYTHONUTF8=1` in MCP server env and always pass `encoding="utf-8"` to `read_text()` / `write_text()`. |
| `database is locked` when multiple agents read concurrently | Opening read connections in default read-write mode without WAL or read-only URI. | Open query connections with `sqlite3.connect(f"file:{path}?mode=ro", uri=True)` and rebuild indexes atomically via temporary file swap. |
| Corrupted `.sqlite3` backup | Copying a live SQLite database file while WAL transactions (`-wal`/`-shm`) are active. | Never `cp` an active WAL file; use SQLite's online `conn.backup(dst_conn)` API—or better yet, back up the plain-text canonical JSON/Markdown source in Git and regenerate `.sqlite3` cleanly. |
| Agent ignores vault constraints | Giant system prompt diluted instructions or `FAILED` records were never queried first. | Enforce scoped routing (`skill_router.py`) and explicitly inject `status='FAILED'` guards into the task brief before code edits. |

---

## 3. Security, Privacy & Backups

1. **Read-Only Query Separation:** Agent retrieval tools open SQLite in `?mode=ro` URI mode with `PRAGMA query_only = ON`, preventing SQL write statements through the query connection while keeping index rebuilds confined to explicit `init` steps.
2. **No Secrets in Vault Records:** Avoid storing API keys, session tokens, personal phone numbers, or absolute workstation paths (such as local user home directories) in canonical records—use `<vault>/` placeholders and environment variables.
3. **Automated Pre-Publish Redaction Scan:** Before sharing or publishing any vault export, run an automated regex scan flagging local drive paths, common credential prefixes (`sk-`, `ghp_`), private identifiers, and disallowed binary extensions (`.sqlite3`, `.env`, `.jsonl`). Regex checks reduce accidental disclosure risk and should still be paired with human review.
4. **Plain-Text Backup Discipline:** Because canonical records and Obsidian Markdown notes are plain text, Git version control plus encrypted offsite backups provide inspectable point-in-time recovery without versioning binary SQLite indexes.

---

## 4. Scaling Recommendations & Honest Production Limitations

The ranges below are **architectural recommendations based on system design trade-offs—not verified universal limits**. Our own tested production vaults currently hold `142` and `35` canonical records (`1.11 ms` median / `3.60 ms` max across 50 warm local desktop SSD queries on the 6-record demo):

| Recommended Target Scale (Rule of Thumb) | Suggested Architecture | Honest Trade-Off |
| :--- | :--- | :--- |
| **Small-to-medium structured vaults (up to tens of thousands of records; 1–5 builders)** | **SQLite FTS5 + Canonical JSON + Obsidian (`IMPLEMENTED` locally up to 142 rows)** | Fast local queries on SSD, minimal setup, consistent across matching SQLite builds. Limited lexical synonym recall unless domain terms and tags stay disciplined. |
| **Large heterogeneous prose corpora with measured synonym recall gaps** | **Hybrid FTS5 + Cloud/API Embeddings (`PROPOSED EXTENSION`)** | Adds Reciprocal Rank Fusion (BM25 + cosine similarity), but introduces API cost, embedding version drift, and re-indexing complexity. |
| **Multi-team concurrent writes + fine-grained access control** | **PostgreSQL (`tsvector` + `pgvector`) + Audit Webhooks (`PROPOSED EXTENSION`)** | Handles multi-user write concurrency and RBAC, but requires managed database operations and loses single-file local simplicity. |

**Key Takeaway:** Most solo builders and small AI automation teams do not initially face a vector-database bottleneck—they face **missing failure logs, unverified claims, and stateless session drift**. Solving canonical record structure and failure-guard retrieval first with SQLite FTS5 provides a strong baseline before adding heavier retrieval infrastructure.

*Future Direction (Deferred): Packaging this methodology into a standalone open-source persistent AI knowledge framework is recorded as a potential future project, intentionally deferred while prioritising active employment applications.*

---

**Previous:** [← Part 4 · Skill Routing & MCP Integration](04-skill-routing-and-mcp-integration.md) · **Back to:** [Section 01 Overview](../README.md)
