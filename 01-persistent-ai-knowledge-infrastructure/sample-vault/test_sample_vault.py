"""Isolated standard-library unittest suite verifying the sanitised knowledge vault,
Obsidian Markdown exporter, specialist skill router, and stdio JSON-RPC MCP server.

Run from repository root:
    python -m unittest discover -s 01-persistent-ai-knowledge-infrastructure/sample-vault -p "test_*.py" -v
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import demo_vault
import sample_skill_router


class TestKnowledgeVaultDemo(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "isolated_vault.sqlite3"
        count = demo_vault.build_index(db_path=self.db_path)
        self.assertEqual(count, 6)

    def tearDown(self) -> None:
        self.tmp_dir.cleanup()

    def test_failed_guard_retrieval(self) -> None:
        hits = demo_vault.search("palette atlas blur", status="FAILED", db_path=self.db_path)
        self.assertGreaterEqual(len(hits), 1)
        self.assertEqual(hits[0]["id"], "v5-low-texel-palette-atlas-blur-failure")
        self.assertEqual(hits[0]["status"], "FAILED")

    def test_verified_cross_domain_retrieval(self) -> None:
        hits_2d = demo_vault.search("heatmap 2D print", db_path=self.db_path)
        self.assertEqual(hits_2d[0]["id"], "kr-018-flat-2d-heatmap-for-static-print")
        hits_vwap = demo_vault.search("VWAP executable asks", db_path=self.db_path)
        self.assertEqual(hits_vwap[0]["id"], "research-office-vwap-diagnostic-isolation")

    def test_malformed_query_resilience(self) -> None:
        # Punctuation and FTS5 operator words must never raise sqlite3.OperationalError
        hits = demo_vault.search('0.64x - (darkening): [GLB] * "NOT"', db_path=self.db_path)
        self.assertGreaterEqual(len(hits), 1)
        self.assertEqual(demo_vault.search("!!! --- ???", db_path=self.db_path), [])

    def test_show_and_stats(self) -> None:
        rec = demo_vault.get_record("roblox-decoupled-vertexcolor-tileable-stud-pipeline", db_path=self.db_path)
        self.assertIsNotNone(rec)
        self.assertEqual(rec["status"], "VERIFIED")
        self.assertIsNone(demo_vault.get_record("non-existent-id", db_path=self.db_path))

        stats = demo_vault.get_stats(db_path=self.db_path)
        self.assertEqual(stats["total_records"], 6)
        self.assertEqual(stats["by_status"]["FAILED"], 2)
        self.assertEqual(stats["by_status"]["VERIFIED"], 3)
        self.assertEqual(stats["by_status"]["APPROVED"], 1)

    def test_obsidian_markdown_export(self) -> None:
        md_dir = Path(self.tmp_dir.name) / "obsidian_notes"
        files = demo_vault.export_obsidian_markdown(md_dir)
        self.assertEqual(len(files), 6)
        v5_md = (md_dir / "v5-low-texel-palette-atlas-blur-failure.md").read_text(encoding="utf-8")
        self.assertIn("status: FAILED", v5_md)
        self.assertIn("[[roblox-decoupled-vertexcolor-tileable-stud-pipeline]]", v5_md)

    def test_skill_router_and_held_gate(self) -> None:
        res = sample_skill_router.route_task("fix blurry Roblox voxel tree texture")
        self.assertTrue(res["selected_skills"])
        top = res["selected_skills"][0]
        self.assertEqual(top["skill"], "3d-material-and-lod-qa")
        self.assertEqual(top["verification_status"], "PRACTICALLY_VERIFIED")
        guard_ids = [g["id"] for g in top["retrieved_guards"]]
        self.assertIn("v5-low-texel-palette-atlas-blur-failure", guard_ids)

        held = sample_skill_router.route_task("rig a plesiosaur dinosaur creature")
        self.assertEqual(held["selected_skills"][0]["verification_status"], "HELD_PENDING_GATE")

    def test_mcp_stdio_jsonrpc_end_to_end(self) -> None:
        server = HERE / "sample_mcp_server.py"
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {
                    "name": "search_knowledge_vault",
                    "arguments": {"query": "palette atlas blur", "status": "FAILED"},
                },
            },
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {
                    "name": "route_task_skills",
                    "arguments": {"task": "design static 2D heatmap for PDF print"},
                },
            },
        ]
        stdin_blob = "\n".join(json.dumps(r) for r in requests) + "\n"
        proc = subprocess.run(
            [sys.executable, str(server)],
            input=stdin_blob,
            capture_output=True,
            text=True,
            check=True,
            timeout=15,
        )
        responses = [json.loads(ln) for ln in proc.stdout.strip().splitlines() if ln.strip()]
        self.assertEqual(len(responses), 4)
        self.assertEqual(responses[0]["result"]["serverInfo"]["name"], "sanitised-knowledge-vault-demo")
        tool_names = [t["name"] for t in responses[1]["result"]["tools"]]
        self.assertIn("search_knowledge_vault", tool_names)
        self.assertIn("route_task_skills", tool_names)

        hits = json.loads(responses[2]["result"]["content"][0]["text"])
        self.assertEqual(hits[0]["id"], "v5-low-texel-palette-atlas-blur-failure")

        routed = json.loads(responses[3]["result"]["content"][0]["text"])
        self.assertEqual(routed["selected_skills"][0]["skill"], "scientific-visualisation-design")


if __name__ == "__main__":
    unittest.main()
