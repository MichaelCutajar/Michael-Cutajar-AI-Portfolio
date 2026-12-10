# 02 · Multi-Agent Orchestration & Implemented MCP Architecture

## Actual Implemented Infrastructure vs Conceptual Governance

A critical distinction in AI workflow engineering is separating **implemented runtime architecture** from **conceptual process diagrams**:

![Multi-Agent Orchestration and Implemented MCP Architecture](../assets/mcp_orchestration_stack.png)

### Layer A — Actual Implemented Stack (Code & Log Verified)
1. **Five Implemented MCP Servers:**
   - `CrazyGames Scout mcp_server.py` — Public Python MCP server exposing structured evidence capture, search-plan confirmation, and validated council submission ([public repo](https://github.com/MichaelCutajar/CrazyGames-Scrapper)).
   - `Roblox_Studio` MCP — Luau execution, Play Solo control, viewport/video capture, and Open Cloud invocation.
   - `blender` MCP (Blender 5.2 LTS) — Scripted geometry, material lab automation, and multi-angle viewport renders.
   - `roblox_visual_intelligence` MCP — Custom 10-tool local Python/OpenCV/FFmpeg server (nearest-neighbor micro-crops, Farneback optical flow, vault search, asset registry queries; 10/10 smoke checks passing, zero local AI models).
   - `figma` MCP — Token inspection and verified 1:1 Figma-to-native-Roblox UI parity checks.
2. **Deterministic Routing & Verification:** `skill_router.py` (`5/5` routing checks across `27` Invictum skills, noting `17` imported S01 skills remain audited-pending-test) + `12` editorial design skills + automated offline test suites (`64/64` Scout, `67/67` P19, `26/26` vault tests).

### Layer B — Conceptual Governance Pattern (Not an Autonomous Daemon)
- **Discover → Specify → Implement → Verify → Decide → Preserve** describes the human-directed operating cadence across projects.
- Codex, Antigravity/Neon, and Claude Code did **not** invoke one another autonomously; I triggered handoffs manually via versioned Markdown/JSON files and explicit approval gates.

## Deep Dive
- **[Agent Role Division & Dated Handoff Ledger](docs/agent-roles-and-handoffs.md)**
