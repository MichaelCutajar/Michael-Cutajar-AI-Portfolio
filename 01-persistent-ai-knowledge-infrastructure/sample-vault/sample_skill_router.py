"""Minimal specialist skill router demonstrating selective context loading.

Instead of loading an entire knowledge vault into every AI session, a task prompt
routes to only the relevant specialist skills and triggers targeted FTS5 failure-guard queries.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from demo_vault import search

SKILL_CATALOG = [
    {
        "skill": "3d-material-and-lod-qa",
        "status": "PRACTICALLY_VERIFIED",
        "keywords": ["texture", "blur", "atlas", "voxel", "tree", "glb", "darkening", "lod", "roblox"],
        "guard_query": "palette atlas blur darkening",
    },
    {
        "skill": "scientific-visualisation-design",
        "status": "PRACTICALLY_VERIFIED",
        "keywords": ["heatmap", "chart", "plot", "3d", "surface", "pdf", "print", "caption"],
        "guard_query": "heatmap 2D print",
    },
    {
        "skill": "quantitative-claim-verification",
        "status": "PRACTICALLY_VERIFIED",
        "keywords": ["vwap", "spread", "orderbook", "pricing", "paper", "audit", "claim"],
        "guard_query": "VWAP executable asks",
    },
    {
        "skill": "organic-creature-rigging",
        "status": "HELD_PENDING_GATE",
        "keywords": ["creature", "dinosaur", "rig", "plesiosaur", "anatomy"],
        "guard_query": "creature artistic failed",
    },
]


def route_task(task_text: str) -> dict:
    low = task_text.lower()
    matched = []
    for entry in SKILL_CATALOG:
        score = sum(1 for kw in entry["keywords"] if kw in low)
        if score > 0:
            guards = search(entry["guard_query"], limit=2)
            matched.append({
                "skill": entry["skill"],
                "verification_status": entry["status"],
                "keyword_matches": score,
                "retrieved_guards": [
                    {"id": g["id"], "status": g["status"], "guard_rule": g["guard_rule"]}
                    for g in guards
                ],
            })
    matched.sort(key=lambda x: x["keyword_matches"], reverse=True)
    return {"task": task_text, "selected_skills": matched}


if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]) or "fix blurry Roblox voxel tree texture"
    print(json.dumps(route_task(prompt), indent=2))
