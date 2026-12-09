# 01 · Persistent AI Knowledge Infrastructure *(Flagship Case Study)*

## Engineering Problem
Stateless AI coding agents reset between sessions and repeatedly rediscover—or reintroduce—expensive failures unless verified constraints, rejected approaches, and domain standards live in an inspectable local system outside chat transcripts.

## Architecture Overview
Across three independent domains, I directed a lightweight, **zero-local-AI** knowledge architecture built strictly on Python standard library, canonical versioned JSON, Markdown/Obsidian notes, and **SQLite FTS5 BM25** full-text search:

| Live System | Scale & Structure | Practical Impact |
| :--- | :--- | :--- |
| **Invictum Studios Vault** | `142` canonical FTS5 rows (`52 VERIFIED`, `75 OBSERVED`, `10 FAILED`, `5 TESTED`) · `27` routed skills · `24/24` passing unit tests | Prevented fresh sessions from repeating 0.64× GLB vertex-colour darkening, blurry palette atlases, and silent primitive tree fallbacks |
| **Polymarket Research Office** | Obsidian cross-agent handoff briefs (`Codex → Claude Code`) · `25/25` SHA-256 hash-verified PDF claim packets | Kept unverified strategy claims out of live code (`0` speculative ideas promoted; VWAP isolated strictly as a diagnostic) |
| **Editorial & Visual Intelligence Vault** | `133` verified deduplicated sources · `35` twenty-field records (`30` approved for portfolio) · `7` tracked contradictions · `12` skills · `2/2` unit tests | Governed portfolio shift to flat 2D empirical heatmaps, direct chart annotations, and AAA contrast while isolating 6 UI transfer ideas from the active game repo |

![Redacted Live FTS5 CLI Retrieval and Dual-Vault Topology](../assets/cli_retrieval_specimen.png)

---

## Run the Working Sanitised SQLite FTS5 Demo Locally

To demonstrate real retrieval without exposing private production vaults, [`sample-vault/`](sample-vault/) contains a self-contained, zero-dependency Python + SQLite FTS5 demo loaded with 6 sanitised canonical records:

```bash
# 1. Initialise the in-folder SQLite FTS5 index & run built-in verification tests
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py --self-test

# 2. Query logged FAILED constraints (prevents repeating known mistakes)
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py search "palette atlas blur" --status FAILED

# 3. Query VERIFIED / APPROVED reusable standards across domains
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py search "heatmap 2D print"

# 4. Run the minimal specialist skill router (loads scoped skills + failure guards only)
python 01-persistent-ai-knowledge-infrastructure/sample-vault/sample_skill_router.py "fix blurry Roblox voxel tree texture"
```

---

## Deeper Technical Documentation (Progressive Disclosure)
- **[Complete Dated Source-to-Implementation Trace (28 Nov → 5 Dec 2026)](docs/failed-to-verified-trace.md)** — How a logged `FAILED` Material Lab texture diagnosis became a `VERIFIED` standard and was retrieved 7 days later to publish 128 permanent Cloud MeshIds.
- **[Editorial & Visual Intelligence Vault Transfer](docs/editorial-vault-transfer.md)** — Applying the same SQLite FTS5 + promotion-gate methodology to an entirely new domain (`133` sources, `35` records, `7` contradictions, separate approval scopes).
- **[Sanitised Obsidian Cross-Agent Handoff Template](sample-vault/sample_obsidian_handoff.md)** — Structured handoff format used between Codex and Claude Code.
