"""Minimal, zero-dependency SQLite FTS5 BM25 knowledge retrieval demo.

Demonstrates the exact retrieval architecture used across Michael Cutajar's
Invictum Studios Vault and Editorial & Visual Intelligence Vault without
requiring local AI embedding models, external services, or private vault data.
"""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORDS_JSON = HERE / "sample_records.json"
DB_PATH = HERE / "sample_vault.sqlite3"


def build_index(db_path: Path = DB_PATH, records_path: Path = RECORDS_JSON) -> int:
    records = json.loads(records_path.read_text(encoding="utf-8"))
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE records (
            id TEXT PRIMARY KEY,
            domain TEXT NOT NULL,
            status TEXT NOT NULL,
            kind TEXT NOT NULL,
            last_verified TEXT NOT NULL,
            title TEXT NOT NULL,
            summary TEXT NOT NULL,
            root_cause TEXT NOT NULL,
            guard_rule TEXT NOT NULL,
            related_ids TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE VIRTUAL TABLE records_fts USING fts5(
            id, domain, status, title, summary, root_cause, guard_rule,
            tokenize='porter unicode61'
        )
    """)
    for r in records:
        conn.execute(
            "INSERT INTO records VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                r["id"], r["domain"], r["status"], r["kind"], r["last_verified"],
                r["title"], r["summary"], r["root_cause"], r["guard_rule"],
                json.dumps(r.get("related_ids", [])),
            ),
        )
        conn.execute(
            "INSERT INTO records_fts VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                r["id"], r["domain"], r["status"], r["title"],
                r["summary"], r["root_cause"], r["guard_rule"],
            ),
        )
    conn.commit()
    conn.close()
    return len(records)


def _fts_or_query(raw: str) -> str:
    tokens = [t for t in re.findall(r"[A-Za-z0-9_]+", raw) if len(t) > 1]
    return " OR ".join(f'"{t}"' for t in tokens) if tokens else '""'


def search(query: str, status: str | None = None, limit: int = 5, db_path: Path = DB_PATH) -> list[dict]:
    if not db_path.exists():
        build_index(db_path)
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    fts_q = _fts_or_query(query)
    sql = """
        SELECT r.*, bm25(records_fts) AS rank
        FROM records_fts
        JOIN records r ON r.id = records_fts.id
        WHERE records_fts MATCH ?
    """
    params: list[object] = [fts_q]
    if status:
        sql += " AND UPPER(r.status) = UPPER(?)"
        params.append(status)
    sql += " ORDER BY rank LIMIT ?"
    params.append(limit)
    rows = [dict(row) for row in conn.execute(sql, params).fetchall()]
    conn.close()
    return rows


def run_self_test() -> None:
    tmp = HERE / "_test_sample_vault.sqlite3"
    try:
        n = build_index(tmp)
        assert n == 6, f"Expected 6 sample records, got {n}"
        res_fail = search("palette atlas blur", status="FAILED", db_path=tmp)
        assert res_fail and res_fail[0]["id"] == "v5-low-texel-palette-atlas-blur-failure"
        res_2d = search("heatmap 2D print", db_path=tmp)
        assert res_2d and res_2d[0]["id"] == "kr-018-flat-2d-heatmap-for-static-print"
        res_vwap = search("VWAP executable asks", db_path=tmp)
        assert res_vwap and res_vwap[0]["id"] == "research-office-vwap-diagnostic-isolation"
        print(f"SELF-TEST PASS: {n} sanitised records indexed; 3/3 BM25 queries matched expected guards.")
    finally:
        if tmp.exists():
            tmp.unlink()


def main() -> None:
    parser = argparse.ArgumentParser(description="Sanitised SQLite FTS5 BM25 Knowledge Vault Demo")
    parser.add_argument("--self-test", action="store_true", help="Run isolated verification tests")
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("init", help="Build SQLite FTS5 index from sample_records.json")
    sp = sub.add_parser("search", help="Search sanitised knowledge records via BM25")
    sp.add_argument("query", help="Plain-English search terms")
    sp.add_argument("--status", help="Optional filter: FAILED, VERIFIED, APPROVED")
    sp.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        return
    if args.cmd == "init":
        n = build_index()
        print(f"Indexed {n} sanitised records into {DB_PATH.name}")
    elif args.cmd == "search":
        hits = search(args.query, status=args.status, limit=args.limit)
        print(json.dumps(hits, indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
