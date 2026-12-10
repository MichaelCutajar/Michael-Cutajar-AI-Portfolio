# Part 1 · Stateless AI Failure Modes, Architecture & SQLite FTS5 / BM25

> **Implementation Scope Tag:** This chapter explains our **actual implemented core** (Python stdlib + canonical JSON + Obsidian Markdown + SQLite FTS5 BM25, used in production across both the Invictum Studios Vault and the Editorial & Visual Intelligence Vault) and explicitly distinguishes it from **optional proposed extensions** (hybrid embeddings, vector DBs, multi-user Postgres).

![Build-Your-Own Persistent AI Knowledge Stack](../../assets/fts5_mcp_build_architecture.png)

---

## 1. The Engineering Problem with Stateless AI Sessions

Modern AI coding and research agents are powerful inside a single context window, yet they fail predictably on multi-week engineering work:

1. **Session Reset & Amnesia:** Every new conversation forgets why a previous approach broke, causing fresh agents to re-introduce bugs that were already diagnosed days earlier.
2. **Prompt Bloat & Context Dilution:** Pasting an entire project wiki or hundreds of rules into every system prompt increases token latency and degrades instruction adherence.
3. **Positive-Outcome Bias:** Teams naturally save working snippets while discarding failed trials—leaving future agents with zero warning against dead ends.
4. **Cross-Agent Drift:** Switching between assistants (for example, Codex for data pipelines, Claude Code for isolated tests, or Antigravity/Neon for 3D/MCP execution) breaks continuity unless state lives in neutral, inspectable files outside vendor chat histories.

**Core Engineering Goal:** Turn verified techniques, explicit failure guards, contradictions, and approval boundaries into an external, deterministic, queryable system that any agent (or human engineer) can query in milliseconds.

---

## 2. Architecture & Technology Selection

Our production knowledge infrastructure separates **durable human-readable storage** from **ephemeral fast retrieval**:

| Layer | Technology Used | Why This Component Exists | Status |
| :--- | :--- | :--- | :--- |
| **1. Source of Truth** | Canonical JSON + Obsidian Markdown (`YAML` frontmatter) | Plain-text, Git-diffable, human-editable, zero vendor lock-in. If the index is deleted, nothing is lost. | `IMPLEMENTED` |
| **2. Retrieval Index** | SQLite `FTS5` virtual table with `BM25` ranking | Ships inside standard CPython (`import sqlite3`, requiring a SQLite build compiled with `FTS5` enabled). Zero pip installs, zero local ML models; measured `1.11 ms` median / `3.60 ms` max across 50 warm local queries on the 6-record desktop demo. | `IMPLEMENTED` |
| **3. Agent Interface** | Scoped Skill Router + CLI (`demo_vault.py`) + MCP `stdio` server | Surfaces relevant verified rules and `FAILED` guards into context for the active task to inform agent behaviour rather than dumping the full vault. | `IMPLEMENTED` + `EDUCATIONAL DEMO` |
| **4. Governance & QA** | Promotion lifecycle + domain-separated approvals + `unittest` CI | Prevents unverified research or domain-specific experiments from silently mutating active production code. | `IMPLEMENTED` + `CI` |

---

## 3. SQLite FTS5 & BM25 Retrieval Fundamentals

SQLite's **Full-Text Search 5 (`FTS5`)** extension builds an inverted index over tokenized text columns and ranks matching documents using **Okapi BM25** (`bm25(table)`).

### How Tokenization & Query Construction Work
In [`sample-vault/demo_vault.py`](../sample-vault/demo_vault.py), we configure FTS5 with:

```sql
CREATE VIRTUAL TABLE records_fts USING fts5(
    id, domain, status, title, summary, root_cause, guard_rule,
    tokenize='porter unicode61'
);
```

- **`unicode61`** splits tokens cleanly on Unicode punctuation/whitespace and normalises case.
- **`porter`** applies Porter stemming so searching `"blurring"` or `"darkened"` still matches `"blur"` and `"darkening"`.
- **Safe OR-Ranked Querying:** Raw user/agent phrases often contain punctuation (`0.64x`, `v5-atlas`, hyphens) that FTS5 treats as syntax operators (`NOT`, column filters). Sanitising tokens with `[A-Za-z0-9_]+` and joining them as `"tok1" OR "tok2" OR "tok3"` prevents syntax crashes while allowing BM25 to rank multi-term matches highest.
- **SQLite BM25 Sign Convention:** In SQLite FTS5, `bm25()` returns **negative floats** where *more negative = better match*, so `ORDER BY bm25(records_fts) ASC` places the highest-relevance record first.

### Why BM25 Works Well for Engineering Vaults
Engineering records contain exact identifiers (`MeshPart.Color`, `V6.2`, `KR-018`, `VWAP`, `CRPS`, `palette atlas`). BM25 naturally rewards rare technical terms (high Inverse Document Frequency) while damping repeated boilerplate (term-frequency saturation and document-length normalisation):

```text
score(D, Q) = sum_{t in Q} IDF(t) * ( f(t, D) * (k1 + 1) ) / ( f(t, D) + k1 * (1 - b + b * |D| / avgdl) )
```

Where `f(t, D)` is term frequency in record `D`, `|D| / avgdl` normalises for record length, and SQLite defaults to `k1 = 1.2`, `b = 0.75`.

---

## 4. Comparison: SQLite FTS5 vs Embeddings, Vector Databases & Plain Grep

Choosing SQLite FTS5 was a deliberate engineering trade-off—not a claim that lexical search beats semantic embeddings in every scenario:

| Criterion | Plain Markdown / `ripgrep` | **SQLite FTS5 + BM25 (Our Core)** | Local Embeddings + Vector DB | Hosted Vector / RAG SaaS |
| :--- | :--- | :--- | :--- | :--- |
| **Dependencies** | None / `rg` binary | **Python stdlib (`sqlite3` with FTS5 enabled)** | PyTorch/ONNX, model weights, Chroma/Qdrant | API keys, network, paid tier |
| **Exact Identifier Recall** (`KR-018`, `0.64x`, `SQLite WAL`) | Exact match only (no ranking) | **Strong (BM25 + Porter stemming)** | Often weaker on rare codes/IDs without hybrid | Good if hybrid enabled |
| **Structured Metadata Filtering** (`status='FAILED'`, domain gates) | Awkward regex parsing | **Native SQL `JOIN` + `WHERE` in 1 query** | Supported (varies by store) | Supported |
| **Conceptual / Synonym Recall** ("blurry" ↔ "fuzzy") | Poor | **Limited to lexical/stemmed overlap** | **Strong** | **Strong** |
| **Repeatability** | High (exact string match) | **Consistent under matching SQLite/Python versions** | Sensitive to model/quantisation versions | Provider model drift possible |
| **Measured / Typical Footprint** | Negligible | **Low local footprint (`1.11 ms` median warm query on 6-record SSD demo; varies with corpus & hardware)** | 500 MB – 4 GB RAM + model load | Network latency |
| **Architectural Recommendation (Not a Verified Universal Limit)** | Small note folders (`< ~50` files) | **Recommended for small-to-medium structured vaults (tested locally up to `142` canonical rows)** | Large heterogeneous prose corpora where synonym recall gaps are measured | Multi-tenant enterprise search |

**Decision Rule:** Start with **SQLite FTS5 + disciplined canonical metadata**. Add **hybrid embeddings** (`PROPOSED EXTENSION`) only when measured retrieval logs show concrete recall failures on synonyms that structured tags and BM25 cannot bridge.

---

**Next:** [Part 2 · Canonical Knowledge Records, Failure Guards & Promotion Gates →](02-canonical-records-and-gates.md)
