# Part 3 · Building a Vault From Scratch, Obsidian Sync & Cross-Agent Recovery

> **Implementation Scope Tag:** Every command below runs against the executable files in [`../sample-vault/`](../sample-vault/) using Python `3.10+` standard library (`sqlite3` compiled with FTS5 support; zero external packages).

---

## 1. Recommended Folder Blueprint

Keep canonical machine-readable records, generated search indexes, human-readable Obsidian notes, and cross-agent handoffs in clean, predictable directories:

```text
my-ai-knowledge-vault/
├── _system/
│   ├── canonical/                 # Source-of-truth JSON files (Git-tracked)
│   ├── vault.py                   # Index builder + read-only FTS5 BM25 CLI
│   ├── skill_router.py            # Scoped skill + guard selector
│   └── vault.sqlite3              # Disposable generated index (.gitignored!)
├── 01-Verified-Standards/         # Auto-exported or curated Obsidian Markdown
├── 02-Failed-Experiments/         # Permanent failure guards (high visibility)
├── 03-Handoffs/                   # Dated cross-agent handoff briefs
├── 04-Skills/                     # Specialist SKILL.md instruction files
└── tests/
    └── test_vault.py              # Isolated regression suite
```

> **Recommended Practice:** Add `*.sqlite3` to `.gitignore` and treat the SQLite index as a **rebuildable derived artifact** compiled from plain-text JSON/Markdown in `_system/canonical/`. This keeps Git diffs inspectable and avoids binary merge conflicts.

---

## 2. Step-by-Step Walkthrough (Executable Now)

From the root of this repository, run the following commands to build, query, inspect, and export the sanitised sample vault:

### Step A — Build the FTS5 Index & Check Vault Stats
```bash
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py init
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py stats
```

**Expected Output:**
```text
Indexed 6 sanitised records into sample_vault.sqlite3
{
  "total_records": 6,
  "by_status": {
    "APPROVED": 1,
    "FAILED": 2,
    "VERIFIED": 3
  },
  "by_domain": {
    "3d-creatures": 1,
    "3d-environment": 2,
    "3d-pipeline": 1,
    "quantitative-research": 1,
    "scientific-visualisation": 1
  }
}
```

### Step B — Query Logged Failure Guards Before Starting Work
```bash
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py search "palette atlas blur" --status FAILED
```

**Expected Output (excerpt):**
```json
[
  {
    "id": "v5-low-texel-palette-atlas-blur-failure",
    "domain": "3d-environment",
    "status": "FAILED",
    "guard_rule": "Never bake flat voxel colour palettes into low-resolution texture atlases for Roblox Studio.",
    "related_ids": "[\"roblox-decoupled-vertexcolor-tileable-stud-pipeline\"]"
  }
]
```

### Step C — Follow a Linked `related_id` to the Verified Fix
```bash
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py show roblox-decoupled-vertexcolor-tileable-stud-pipeline
```

This retrieves the complete canonical JSON record for the verified V6.2 solution—including its downstream link to `studio-glb-vertexcolor-darkening-fix`.

---

## 3. Connecting Obsidian & Structured Markdown Records

Why pair SQLite FTS5 with **Obsidian**?
- **SQLite FTS5** is optimised for *machines* (AI agents running fast filtered BM25 queries over CLI or MCP).
- **Obsidian** is optimised for *humans* (browsing wikilinks `[[...]]`, reviewing YAML frontmatter, reading dated handoffs, and inspecting graph connections across projects).

To reduce drift between JSON records and Obsidian notes, generate Markdown views directly from canonical JSON using `export-md` (replace `./obsidian_sample_notes` with any temporary folder path on Linux, macOS, or Windows):

```bash
python 01-persistent-ai-knowledge-infrastructure/sample-vault/demo_vault.py export-md --out ./obsidian_sample_notes
```

Each exported note includes clean YAML frontmatter (`id`, `status`, `domain`, `last_verified`) plus Obsidian wikilinks (`[[roblox-decoupled-vertexcolor-tileable-stud-pipeline]]`) connecting failures straight to verified solutions. Opening that output folder in Obsidian renders a browsable, interlinked knowledge graph.

---

## 4. Recovering Context Across Agents & Sessions

When switching between different AI assistants (for instance, our verified June 2026 workflow where **Codex** completed SQLite data auditing and wrote an Obsidian handoff brief for **Claude Code**, receipt `H03`), prefer a **structured 3-part Handoff Brief** over pasting raw chat transcripts (see [`../sample-vault/sample_obsidian_handoff.md`](../sample-vault/sample_obsidian_handoff.md)):

1. **Objective & Hard Boundaries:** Exact owner instruction and what the next agent is explicitly instructed not to modify.
2. **Verified Baseline State:** Dated file counts, schema hashes, and active `FAILED` guard IDs from the vault.
3. **Acceptance Criteria & Resume Command:** Exact verification command (`unittest` / `pytest` / read-only SQL query) to run before closing the session.

**Session Startup Protocol:**
1. Read the latest handoff note (`03-Handoffs/`).
2. Run `sample_skill_router.py "<current task>"` to surface scoped specialist skills and relevant `FAILED` / `VERIFIED` guards into context (measured `~1–4 ms` per local SQLite query on the 6-record demo; total CLI startup depends on local Python launch time).
3. Execute work and run isolated verification tests.
4. Before closing the session, append any newly discovered failure or verified technique back into canonical JSON and rebuild the FTS5 index.

---

**Previous:** [← Part 2 · Canonical Records & Gates](02-canonical-records-and-gates.md) · **Next:** [Part 4 · Specialist Skill Routing & MCP Integration →](04-skill-routing-and-mcp-integration.md)
