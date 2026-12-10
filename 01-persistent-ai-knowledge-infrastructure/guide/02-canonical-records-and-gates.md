# Part 2 · Designing Canonical Records, Failure Guards & Promotion Gates

> **Implementation Scope Tag:** Both the 10-field **Production Record Schema** (used in [`sample-vault/sample_records.json`](../sample-vault/sample_records.json) and the Invictum Vault) and the 20-field **Research Extraction Schema** + 8-stage promotion lifecycle (used in the Editorial & Visual Intelligence Vault) are `IMPLEMENTED` locally.

---

## 1. Why Unstructured Notes Underperform in AI Workflows

A free-form paragraph such as *"we tried a texture atlas and it looked bad so we switched to vertex colours"* is hard for an AI agent to filter reliably because it lacks:
- A stable **canonical ID** to deduplicate updates.
- An explicit **status** (`FAILED` vs `VERIFIED` vs `OBSERVED`) so agents can surface negative constraints before editing code.
- A **verification date** and **evidence pointer** separating recent measurements from outdated assumptions.
- A clear separation between **observed findings** and **agent interpretation**.

---

## 2. Canonical Record Field Design (Deduplicated Summary)

Rather than duplicating full JSON payloads here, inspect the complete 6-record specimen directly in [`sample-vault/sample_records.json`](../sample-vault/sample_records.json). Each production record uses ten structured fields:

| Field | Role in Retrieval & Governance |
| :--- | :--- |
| `id` | Stable kebab-case identifier (e.g., `v5-low-texel-palette-atlas-blur-failure`) preventing duplicate entries across sessions. |
| `domain` · `kind` | Scopes retrieval (`3d-environment`, `quantitative-research`, `scientific-visualisation`) and distinguishes bugs, techniques, decisions, and gates. |
| `status` | Controlled enum (`OBSERVED`, `TESTED`, `VERIFIED`, `FAILED`, `APPROVED`, `DEPRECATED`) enabling SQL `WHERE status = 'FAILED'` guard lookups. |
| `last_verified` | ISO date recording when the observation or fix was last checked against real outputs. |
| `title` · `summary` · `root_cause` | Indexed by SQLite FTS5 BM25 for plain-English technical queries. |
| `guard_rule` | Concise imperative constraint surfaced into agent context before task execution. |
| `related_ids` | Explicit graph links pairing a `FAILED` record with the `VERIFIED` record that resolved it. |

**Extended 20-Field Research Schema:** When indexing external academic literature (see [Editorial & Visual Intelligence Vault Transfer](../docs/editorial-vault-transfer.md) for inventory counts), we add bibliographic provenance (`source_id`, `doi_or_url`, `source_classification`, `access_status`), explicit separation of `source_actual_finding` vs `agent_interpretation`, `limitations`, `conflicting_research`, and domain-specific approval columns (`portfolio_approval`, `general_docs_approval`, `roblox_approval`).

---

## 3. Failure Records Inform Agent Behaviour (Not Automatic Enforcement)

In AI-assisted workflows, logging **`FAILED` records** is as valuable as logging working patterns because frontier models often default toward common generic approaches that fail under domain-specific constraints.

**Important Operational Distinction:** Surfacing a `FAILED` guard rule into an AI session **informs and constrains agent reasoning—it does not mechanically guarantee LLM compliance.** Hard enforcement still requires automated test suites, schema validation, asset registries, and human review gates.

1. Keep rejected experiments, invalid benchmarks, and failed visual reviews as permanent `FAILED` records rather than overwriting them.
2. When a controlled test verifies a replacement, log a separate `VERIFIED` record and connect both via `related_ids` (see our dated trace in [Failed-to-Verified Trace](../docs/failed-to-verified-trace.md)).
3. Query `FAILED` records during task startup before generating implementation edits.

---

## 4. Promotion Lifecycle & Domain-Separated Approvals

Verifying a source or passing an isolated test does **not** automatically justify changing production systems. We separate discovery from domain adoption through an explicit 8-stage promotion lifecycle:

```text
DISCOVERED
  └─> SOURCE VERIFIED          (authentic URL/DOI/SHA-256 confirmed)
        └─> EXTRACTED          (structured record written; findings != interpretation)
              └─> CRITICALLY REVIEWED   (limitations & contradictions logged)
                    └─> APPLICATION CANDIDATE
                          └─> PRACTICALLY TESTED    (controlled single-variable test)
                                ├─> APPROVED FOR REUSE   (per-domain human sign-off)
                                └─> REJECTED OR SUPERSEDED
```

Approvals are tracked independently per domain (for example, approving a flat 2D heatmap standard for static A4 portfolio layout while holding UI transfer proposals isolated from active game development—detailed in [Editorial Vault Transfer](../docs/editorial-vault-transfer.md)).

---

**Previous:** [← Part 1 · Architecture & SQLite FTS5](01-architecture-and-sqlite-fts5.md) · **Next:** [Part 3 · Build From Scratch, Obsidian & Cross-Agent Recovery →](03-build-from-scratch-and-obsidian.md)
