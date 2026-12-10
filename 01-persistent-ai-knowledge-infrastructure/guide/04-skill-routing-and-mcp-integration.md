# Part 4 · Specialist Skill Routing & Model Context Protocol (MCP) Integration

> **Implementation Scope Tag:**
> - **Implemented Production Infrastructure:** `skill_router.py` (`27` Invictum skills, `5/5` routing checks passing; `17` imported S01 skills explicitly tracked as audited-pending-test), `12` Editorial Design Vault skills, and `5` live MCP servers (`CrazyGames Scout`, `Roblox_Studio`, `blender`, `figma`, `roblox_visual_intelligence`).
> - **Simplified Educational Demonstration:** [`sample-vault/sample_skill_router.py`](../sample-vault/sample_skill_router.py), [`sample-vault/sample_mcp_server.py`](../sample-vault/sample_mcp_server.py), and [`sample-vault/mcp_config.example.json`](../sample-vault/mcp_config.example.json) are zero-dependency stdlib educational implementations readers can run immediately without external SDK installs.

---

## 1. Why Deterministic Skill Routing Beats Giant System Prompts

Loading every project rule, checklist, and historical failure into every AI prompt degrades output quality:
- **Context Saturation:** Irrelevant instructions compete for attention with the active task.
- **Hidden Untested Skills:** Mixing practically verified skills with unverified experimental imports creates silent reliability gaps.

Our solution uses a **two-stage deterministic router**:
1. Match the incoming task description against concise skill triggers.
2. Return **only** the matching specialist skills (explicitly surfacing each skill's `verification_status`, e.g., `PRACTICALLY_VERIFIED` vs `HELD_PENDING_GATE`) together with targeted SQLite FTS5 `FAILED` and `VERIFIED` guards for that exact domain.

### Executable Skill Router Demo
```bash
python 01-persistent-ai-knowledge-infrastructure/sample-vault/sample_skill_router.py "fix blurry Roblox voxel tree texture"
```

**Expected Output:**
```json
{
  "task": "fix blurry Roblox voxel tree texture",
  "selected_skills": [
    {
      "skill": "3d-material-and-lod-qa",
      "verification_status": "PRACTICALLY_VERIFIED",
      "keyword_matches": 5,
      "retrieved_guards": [
        {
          "id": "v5-low-texel-palette-atlas-blur-failure",
          "status": "FAILED",
          "guard_rule": "Never bake flat voxel colour palettes into low-resolution texture atlases for Roblox Studio."
        },
        {
          "id": "roblox-decoupled-vertexcolor-tileable-stud-pipeline",
          "status": "VERIFIED",
          "guard_rule": "Pair with MeshPart.Color = Color3.new(1, 1, 1) to prevent Studio's 0.64x Medium Stone Grey GLB darkening."
        }
      ]
    }
  ]
}
```

Notice that a creature-rigging task (`"rig a plesiosaur dinosaur"`) returns `"verification_status": "HELD_PENDING_GATE"` alongside the logged `phase11-held-out-creature-artistic-fail` guard—surfacing the block clearly in agent context so the agent and reviewer can halt unreviewed expansion. *(As noted in Part 2, retrieved guard rules inform agent behaviour rather than mechanically guaranteeing LLM compliance; automated tests and human review remain the hard enforcement layer.)*

---

## 2. Integrating the Vault with Model Context Protocol (MCP)

Exposing a local knowledge vault over **MCP (`stdio` JSON-RPC 2.0)** allows MCP-compatible clients to query verified standards and `FAILED` guards through structured tool calls rather than ad-hoc shell quoting.

### Supported Protocol Version & Compatibility Scope (`EDUCATIONAL DEMO`)
[`sample-vault/sample_mcp_server.py`](../sample-vault/sample_mcp_server.py) is a minimal standard-library educational demonstration implementing:
- **Protocol Version:** MCP `2024-11-05` (`protocolVersion: "2024-11-05"` in `initialize` response).
- **Transport & Methods:** Newline-delimited JSON-RPC 2.0 over `stdin`/`stdout` supporting `initialize`, `tools/list`, `tools/call`, and silent handling of `notifications/*`. *(HTTP/SSE transport, MCP `resources`, `prompts`, and `Content-Length` framing are intentionally out of scope for this minimal educational script.)*
- **Tested vs Theoretical Client Compatibility:**
  - **Tested Directly (`VERIFIED`):** Automated end-to-end Python `subprocess` JSON-RPC 2.0 round-trips (`initialize`, `tools/list`, `tools/call`) in [`sample-vault/test_sample_vault.py`](../sample-vault/test_sample_vault.py) and GitHub Actions CI.
  - **Theoretical / Not Individually Tested:** Live GUI integration of this simplified educational script inside specific third-party desktop clients (such as Claude Desktop, Cursor, VS Code, or Codex CLI) has **not** been individually tested; client-specific handshake or transport expectations may require wrapping the same Python functions in the official `mcp` SDK (`FastMCP`).

### Tools Exposed by `sample_mcp_server.py`

| MCP Tool Name | Inputs | Purpose |
| :--- | :--- | :--- |
| `search_knowledge_vault` | `query` (str), optional `status` (`FAILED`/`VERIFIED`/`APPROVED`), `limit` (int) | Runs read-only SQLite FTS5 BM25 retrieval |
| `get_record_by_id` | `record_id` (str) | Fetches the complete canonical record including `related_ids` |
| `route_task_skills` | `task` (str) | Returns scoped specialist skills + relevant failure guards |

### Sample MCP Client Configuration (`mcp_config.example.json`)
See [`sample-vault/mcp_config.example.json`](../sample-vault/mcp_config.example.json):

```json
{
  "mcpServers": {
    "sanitised-knowledge-vault-demo": {
      "command": "python",
      "args": [
        "<path-to-repo>/01-persistent-ai-knowledge-infrastructure/sample-vault/sample_mcp_server.py"
      ],
      "env": {
        "PYTHONUTF8": "1"
      }
    }
  }
}
```

### Testing the MCP Server Over Real `stdio` JSON-RPC
Because `sample_mcp_server.py` speaks newline-delimited JSON-RPC 2.0 over `stdin`/`stdout`, you can verify it end-to-end without any GUI client:

```bash
python -c "import json, subprocess, sys; p=subprocess.Popen([sys.executable, '01-persistent-ai-knowledge-infrastructure/sample-vault/sample_mcp_server.py'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True); req={'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'search_knowledge_vault','arguments':{'query':'palette atlas blur','status':'FAILED'}}}; out,_=p.communicate(json.dumps(req)+'\n'); print(out)"
```

*(This exact end-to-end subprocess JSON-RPC round-trip is verified automatically inside [`sample-vault/test_sample_vault.py`](../sample-vault/test_sample_vault.py) and our GitHub Actions workflow.)*

### Production SDK Pattern (Optional `FastMCP` Upgrade)
Our educational demo uses zero external libraries so anyone can run it immediately. In production environments where installing the official Python `mcp` SDK is acceptable (`pip install mcp`), the same `search()` and `route_task()` functions wrap cleanly inside `@mcp.tool()` decorators—leaving your core SQLite retrieval logic untouched and independently unit-testable.

---

**Previous:** [← Part 3 · Build From Scratch & Obsidian](03-build-from-scratch-and-obsidian.md) · **Next:** [Part 5 · Testing, Troubleshooting, Security & Scaling →](05-testing-security-and-scaling.md)
