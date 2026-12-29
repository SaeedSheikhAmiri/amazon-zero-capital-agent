#!/usr/bin/env python3
"""Build the $8,000/week niche decision matrix from the recorded datasets.

Inputs (all in research/data/):
  niche-dataset.json              curated niche facts + analyst scores
  demand-signal.json              autocomplete demand proxy (collect_research_data.py)
  creator-connections-2026-11.json Creator Connections bonus stats by category
  ../../agent/data/commission_rates_us.json  standard Associates rates (US, Dec 2026)

Outputs:
  niche-matrix.csv / niche-matrix.md / niche-matrix.json

Funnel assumptions (updated 29 Dec 2026 with published benchmarks — see docs/07):
  Calibrated: 5% of pageviews click an Amazon link; 7% of Amazon clicks become orders.
     (funn.to 2026: buyer-intent review pages 3–8% CTR; Geniuslink 400k clicks: 11.1% Amazon
      conversion; funn.to FAQ: affiliate click-to-sale ~3–10%; high-ticket is usually lower.)
  Optimistic: 15% CTR, 8% conversion (heavily optimized warm pages).
  Earlier (now discarded) assumption of 25% CTR was ~5x the published buyer-intent benchmark.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DATA = REPO / "research" / "data"
RATES = REPO / "agent" / "data" / "commission_rates_us.json"

TARGET_WEEK = 8000.0
TARGET_MONTH = TARGET_WEEK * 52 / 12

CAL_CTR, CAL_CONV = 0.05, 0.07
OPT_CTR, OPT_CONV = 0.15, 0.08
TRAFFIC_EASE_AT_PV = 50000.0

CONF = {"high": 1.0, "medium": 0.6, "low": 0.3}


def main() -> int:
    dataset = json.loads((DATA / "niche-dataset.json").read_text(encoding="utf-8"))
    demand = json.loads((DATA / "demand-signal.json").read_text(encoding="utf-8"))["niches"]
    cc = json.loads((DATA / "creator-connections-2026-11.json").read_text(encoding="utf-8"))["categories"]
    rates = json.loads(RATES.read_text(encoding="utf-8"))["rates"]

    rows = []
    for n in dataset["niches"]:
        nid = n["id"]
        base = rates[n["category_key"]]
        cc_cat = cc.get(n["cc_category"], {})
        bonus = cc_cat.get("median_bonus_pct", 0.0) / 100.0
        eff = base + bonus
        avg = float(n["avg_order_usd"])
        com_base = avg * base
        com_cc = avg * eff

        sales_cc = TARGET_MONTH / com_cc
        sales_base = TARGET_MONTH / com_base
        clicks_cc = sales_cc / CAL_CONV
        pv_cc = clicks_cc / CAL_CTR
        pv_base = (sales_base / CAL_CONV) / CAL_CTR
        pv_opt = (sales_cc / OPT_CONV) / OPT_CTR

        d = demand.get(nid, {})
        sugg = d.get("suggestion_count", 0)
        comm_share = d.get("commercial_share", 0.0)
        liquidity = min(1.0, cc_cat.get("with_any_sales_pct", 0) / 40.0)
        conf = (CONF.get(n.get("category_confidence", "medium"), 0.6) + CONF.get(n.get("price_confidence", "medium"), 0.6)) / 2
        traffic_ease = min(1.0, TRAFFIC_EASE_AT_PV / pv_cc) if pv_cc else 0.0

        score = 100 * (
            0.40 * traffic_ease
            + 0.15 * liquidity
            + 0.10 * min(1.0, sugg / 30.0)
            + 0.10 * (n["buyer_intent"] / 5.0)
            + 0.10 * (n["content_ease"] / 5.0)
            + 0.15 * conf
        ) * (1 - 0.30 * n["competition"])

        rows.append({
            "id": nid,
            "niche": n["name_en"],
            "niche_fa": n["name_fa"],
            "category_key": n["category_key"],
            "category_conf": n["category_confidence"],
            "cc_category": n["cc_category"],
            "base_rate_pct": round(base * 100, 2),
            "cc_median_pct": round(bonus * 100, 2),
            "eff_rate_pct": round(eff * 100, 2),
            "avg_order_usd": avg,
            "commission_base_usd": round(com_base, 2),
            "commission_cc_usd": round(com_cc, 2),
            "sales_mo_cc": round(sales_cc),
            "clicks_mo_cc": round(clicks_cc),
            "pv_mo_cc": round(pv_cc),
            "pv_mo_base": round(pv_base),
            "pv_mo_optimistic": round(pv_opt),
            "suggestions": sugg,
            "commercial_share": comm_share,
            "cc_any_sales_pct": cc_cat.get("with_any_sales_pct"),
            "cc_campaigns": cc_cat.get("campaigns"),
            "competition": n["competition"],
            "buyer_intent": n["buyer_intent"],
            "content_ease": n["content_ease"],
            "seasonality": n["seasonality"],
            "confidence": round(conf, 2),
            "score": round(score, 1),
        })

    rows.sort(key=lambda r: r["score"], reverse=True)
    for i, r in enumerate(rows, 1):
        r["rank"] = i

    (DATA / "niche-matrix.json").write_text(
        json.dumps({
            "target_week_usd": TARGET_WEEK,
            "target_month_usd": round(TARGET_MONTH, 2),
            "assumptions_calibrated": {"pageview_to_amazon_click": CAL_CTR, "click_to_order": CAL_CONV},
            "assumptions_optimistic": {"pageview_to_amazon_click": OPT_CTR, "click_to_order": OPT_CONV},
            "scoring": "score = 100*(0.40*traffic_ease + 0.15*cc_liquidity + 0.10*demand_proxy + 0.10*buyer_intent/5 + 0.10*content_ease/5 + 0.15*confidence)*(1-0.30*competition); traffic_ease=min(1, 50000/pv_mo_cc)",
            "rows": rows,
        }, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    with (DATA / "niche-matrix.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        "# Niche decision matrix — path to $8,000/week (calibrated)",
        "",
        f"Generated from the recorded datasets on {dataset['meta']['created']} (rerun: `python3 scripts/build_niche_matrix.py`).",
        "",
        f"- Target: **${TARGET_WEEK:,.0f}/week = ${TARGET_MONTH:,.0f}/month**",
        f"- **Calibrated funnel (base case):** {CAL_CTR:.0%} of pageviews click an Amazon link; {CAL_CONV:.1%} of Amazon clicks become orders (0.35% of pageviews → order).",
        f"- **Optimistic funnel:** {OPT_CTR:.0%} CTR; {OPT_CONV:.1%} conversion (warm/optimized pages only).",
        "- `base` = standard Associates link rate only; `with CC` = base + Creator Connections median bonus for that category (only campaign ASINs, budget-limited — upside, not guaranteed).",
        "- `pv/mo CC` = pageviews/month needed at the calibrated funnel with the CC bonus; `pv/mo base` = without any CC bonus (floor); `pv/mo optimistic` = best-case funnel with CC.",
        "- Scores are a weighted decision aid (weights in `niche-matrix.json`), not a prediction. Confidence flags uncertainty in category mapping / price.",
        "",
        "| # | Niche | Base % | CC % | Eff % | $/sale CC | Sales/mo | Clicks/mo | pv/mo CC | pv/mo base | pv/mo opt. | Conf | Comp | Score |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['rank']} | {r['niche']} | {r['base_rate_pct']:.1f} | {r['cc_median_pct']:.1f} | {r['eff_rate_pct']:.1f} | "
            f"${r['commission_cc_usd']:.0f} | {r['sales_mo_cc']:,} | {r['clicks_mo_cc']:,} | {r['pv_mo_cc']:,} | "
            f"{r['pv_mo_base']:,} | {r['pv_mo_optimistic']:,} | {r['confidence']:.2f} | {r['competition']:.2f} | **{r['score']}** |"
        )
    lines += [
        "",
        "## How to read this",
        "",
        "- **The binding constraint is qualified traffic.** At the calibrated funnel, 1,000 pageviews produce ~0.35 orders.",
        "- A niche is only attractive if `$/sale CC` is large enough that the required `pv/mo CC` is small (e.g., ≤50k pageviews/month is a serious, multi-year-scale media asset; ≥150k is not realistic for a single new site).",
        "- **Real life sits between `pv/mo CC` and `pv/mo base`**: only campaign ASINs earn the bonus, campaigns have budgets and run out, and high-ticket buyers convert below the 11% Amazon average.",
        "- Confidence = average of category-mapping and price confidence (high=1, medium=0.6, low=0.3). Low-confidence rows must be verified before deciding.",
        "- Category rates: `agent/data/commission_rates_us.json` (US standard link, checked 16 Dec 2026). Creator Connections medians: `creator-connections-2026-11.json` (88,753 campaigns, Oct–Nov 2026). Funnel benchmarks: `benchmarks-2026.json`.",
        "",
        "## Data still missing before a final decision",
        "",
        "- Real monthly search volumes per keyword (autocomplete count is only a proxy).",
        "- Live SERP competition (who ranks, domain strength).",
        "- Which brands actually run Creator Connections campaigns in each niche right now (needs an approved Associates account + Creator Stars Bronze).",
        "- Actual Amazon category of uncertain ASINs (projectors, e-bikes, power stations, 3D printers, grills, cold plunge, Cricut).",
        "",
    ]
    (DATA / "niche-matrix.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"target: ${TARGET_WEEK:,.0f}/week = ${TARGET_MONTH:,.0f}/month  calibrated CTR {CAL_CTR:.0%}, conv {CAL_CONV:.1%}\n")
    print(f"{'#':>2}  {'niche':<42} {'eff%':>5} {'$/CC':>7} {'sales':>5} {'clicks':>6} {'pv/mo CC':>9} {'pv/mo base':>10} {'pv/mo opt':>9} {'conf':>4} {'score':>5}")
    for r in rows:
        print(f"{r['rank']:>2}  {r['niche'][:42]:<42} {r['eff_rate_pct']:>5.1f} {r['commission_cc_usd']:>7.0f} {r['sales_mo_cc']:>5} {r['clicks_mo_cc']:>6} "
              f"{r['pv_mo_cc']:>9,} {r['pv_mo_base']:>10,} {r['pv_mo_optimistic']:>9,} {r['confidence']:>4.2f} {r['score']:>5.1f}")
    print(f"\nWrote {DATA / 'niche-matrix.md'} , niche-matrix.csv , niche-matrix.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
