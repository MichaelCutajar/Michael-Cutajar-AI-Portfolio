"""Minimal zero-dependency JSON-RPC 2.0 stdio MCP server (EDUCATIONAL DEMO).

Targets MCP protocol version 2024-11-05 over newline-delimited stdio JSON-RPC 2.0
(methods: initialize, tools/list, tools/call, notifications/*).
Exposes three read-only tools backed by our sanitised SQLite FTS5 knowledge vault:
  - search_knowledge_vault
  - get_record_by_id
  - route_task_skills

Compatibility scope:
  - Tested directly via Python subprocess JSON-RPC round-trips in test_sample_vault.py.
  - Not individually tested inside third-party desktop MCP clients (Claude Desktop,
    Cursor, VS Code); for production client compatibility, wrap demo_vault.py and
    sample_skill_router.py in the official Python MCP SDK.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from demo_vault import get_record, search
from sample_skill_router import route_task

SERVER_INFO = {
    "name": "sanitised-knowledge-vault-demo",
    "version": "1.0.0",
}

TOOLS = [
    {
        "name": "search_knowledge_vault",
        "description": "Search sanitised canonical knowledge records using read-only SQLite FTS5 BM25.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Plain-English search terms."},
                "status": {"type": "string", "description": "Optional filter: FAILED, VERIFIED, or APPROVED."},
                "limit": {"type": "integer", "default": 5},
            },
            "required": ["query"],
        },
    },
    {
        "name": "get_record_by_id",
        "description": "Retrieve a single canonical knowledge record by its exact ID.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "record_id": {"type": "string", "description": "Canonical kebab-case record ID."},
            },
            "required": ["record_id"],
        },
    },
    {
        "name": "route_task_skills",
        "description": "Route a task description to scoped specialist skills plus relevant FAILED/VERIFIED guards.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "task": {"type": "string", "description": "Short description of the engineering task."},
            },
            "required": ["task"],
        },
    },
]


def handle_request(req: dict) -> dict | None:
    req_id = req.get("id")
    method = req.get("method", "")
    params = req.get("params") or {}

    # JSON-RPC notifications have no id and require no response
    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}

    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        try:
            if name == "search_knowledge_vault":
                payload = search(
                    query=str(args.get("query", "")),
                    status=args.get("status"),
                    limit=int(args.get("limit", 5)),
                )
            elif name == "get_record_by_id":
                payload = get_record(str(args.get("record_id", "")))
                if payload is None:
                    payload = {"error": f"Record not found: {args.get('record_id')}"}
            elif name == "route_task_skills":
                payload = route_task(str(args.get("task", "")))
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Unknown tool: {name}"},
                }
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
                    "isError": False,
                },
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32000, "message": str(exc)},
            }

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def main() -> None:
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            req = json.loads(raw)
        except json.JSONDecodeError as exc:
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}}
        else:
            resp = handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
