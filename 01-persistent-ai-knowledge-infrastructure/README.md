# 01 · Persistent AI Knowledge Infrastructure *(Flagship Case Study & Build Guide)*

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

## Build-Your-Own Engineering Guide (5-Part Progressive Deep Dive)

Want to build this exact local-first AI knowledge stack for your own workflows? Follow the step-by-step **[Build-Your-Own Guide](guide/README.md)** (zero external dependencies; clearly separates implemented core from educational demos and optional extensions):

1. **[Architecture, Technology Selection & SQLite FTS5 / BM25](guide/01-architecture-and-sqlite-fts5.md)** *(incl. trade-off matrix vs vector databases & embeddings)*
2. **[Canonical Knowledge Records, Failure Guards & Promotion Gates](guide/02-canonical-records-and-gates.md)**
3. **[Building From Scratch, Obsidian Sync & Cross-Agent Recovery](guide/03-build-from-scratch-and-obsidian.md)**
4. **[Specialist Skill Routing & MCP `stdio` Server Integration](guide/04-skill-routing-and-mcp-integration.md)**
5. **[Testing, Troubleshooting, Security, Backups & Scaling](guide/05-testing-security-and-scaling.md)**

---

## Run the Working Sanitised Demo Locally (Python 3.10+ with SQLite FTS5)

[`sample-vault/`](sample-vault/) provides a self-contained, zero-dependency educational demonstration (requiring a Python `3.10+` build with SQLite `FTS5` enabled) loaded with 6 sanitised canonical records, an Obsidian Markdown exporter, a specialist skill router, a minimal MCP `2024-11-05` `stdio` server demo, and an automated `unittest` suite:

```bash
# 1. Run the full isolated verification suite (FTS5, Obsidian export, Router, MCP stdio)
python -m unittest discover -s 01-persistent-ai-knowledge-infrastructure/sample-vault -p "test_*.py" -v

# 2. Query logged FAILED constraints (informs agent planning before code edits)
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py search "palette atlas blur" --status FAILED

# 3. Inspect stats or export Obsidian-ready Markdown notes with [[wikilinks]]
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py stats
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py export-md --out ./obsidian_sample

# 4. Run the specialist skill router (surfaces scoped skills + relevant failure guards)
python 01-persistent-ai-knowledge-infrastructure/sample-vault/sample_skill_router.py "fix blurry Roblox voxel tree texture"
```

*(See [`sample-vault/mcp_config.example.json`](sample-vault/mcp_config.example.json) for sample client wiring—note that third-party desktop client integration is theoretical/untested for this minimal demo script; automated subprocess JSON-RPC tests run via [`.github/workflows/verify-knowledge-examples.yml`](../.github/workflows/verify-knowledge-examples.yml).)*

---

## Deeper Production Evidence
- **[Complete Dated Source-to-Implementation Trace (28 Nov → 5 Dec 2026)](docs/failed-to-verified-trace.md)** — How a logged `FAILED` Material Lab texture diagnosis became a `VERIFIED` standard and was retrieved 7 days later to publish 128 permanent Cloud MeshIds.
- **[Editorial & Visual Intelligence Vault Transfer](docs/editorial-vault-transfer.md)** — Applying the same SQLite FTS5 + promotion-gate methodology to an entirely new domain (`133` sources, `35` records, `7` contradictions, separate approval scopes).
- **[Sanitised Obsidian Cross-Agent Handoff Template](sample-vault/sample_obsidian_handoff.md)** — Structured handoff format used between Codex and Claude Code.

*Future Consideration (Not In Development): Packaging this knowledge-vault pattern into a standalone open-source framework is noted as a possible future project, deferred while prioritising active employment applications.*
