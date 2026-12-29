#!/usr/bin/env python3
"""Collect free demand signals (Google + YouTube autocomplete) for every niche in the dataset.

Writes:
  research/data/autocomplete.json   raw suggestions + scores per seed (dated, rerunnable)
  research/data/demand-signal.json  per-niche summary used by build_niche_matrix.py

Usage: python3 scripts/collect_research_data.py [--offline]
"""

from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from agent.keywords import expand  # noqa: E402

DATA = REPO / "research" / "data"
SOURCES = ("google", "youtube")


def main() -> int:
    offline = "--offline" in sys.argv
    dataset = json.loads((DATA / "niche-dataset.json").read_text(encoding="utf-8"))
    raw_out: dict = {
        "retrieved_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "method": "Google Suggest + YouTube Suggest autocomplete (free, no API key). Suggestion count and commercial share are DEMAND PROXIES, not search volumes.",
        "offline": offline,
        "seeds": {},
    }
    demand: dict = {
        "retrieved_utc": raw_out["retrieved_utc"],
        "note": "suggestion_count = unique autocomplete suggestions (Google+YouTube) for the niche seeds; commercial_share = share of suggestions containing commercial-intent words; top_keywords = highest-scoring uncovered ideas. Proxy only — replace with real keyword-tool volumes before final decision.",
        "niches": {},
    }

    for niche in dataset["niches"]:
        nid = niche["id"]
        all_items: dict[str, dict] = {}
        seed_notes: dict[str, list] = {}
        for seed in niche["seeds"]:
            items, notes = expand(seed, sources=SOURCES, limit=40, online=not offline)
            seed_notes[seed] = notes
            raw_out["seeds"][seed] = {
                "niche_id": nid,
                "count": len(items),
                "notes": notes,
                "items": [
                    {"keyword": i["keyword"], "intent": i["intent"], "score": i["score"], "sources": i["sources"]}
                    for i in items
                ],
            }
            for i in items:
                cur = all_items.get(i["keyword"])
                if cur is None or i["score"] > cur["score"]:
                    all_items[i["keyword"]] = {"keyword": i["keyword"], "intent": i["intent"], "score": i["score"], "sources": i["sources"]}
            time.sleep(0.15)

        items_sorted = sorted(all_items.values(), key=lambda x: x["score"], reverse=True)
        total = len(items_sorted)
        commercial = sum(1 for i in items_sorted if i["intent"] == "commercial")
        demand["niches"][nid] = {
            "name_en": niche["name_en"],
            "seeds": niche["seeds"],
            "suggestion_count": total,
            "commercial_count": commercial,
            "commercial_share": round(commercial / total, 3) if total else 0.0,
            "top_keywords": [i["keyword"] for i in items_sorted[:8]],
            "seed_notes": seed_notes,
        }
        print(f"{nid:<22} suggestions={total:<4} commercial={commercial:<3} top='{items_sorted[0]['keyword'] if items_sorted else '-'}'")

    (DATA / "autocomplete.json").write_text(json.dumps(raw_out, ensure_ascii=False, indent=2), encoding="utf-8")
    (DATA / "demand-signal.json").write_text(json.dumps(demand, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nWrote {DATA / 'autocomplete.json'}")
    print(f"Wrote {DATA / 'demand-signal.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
