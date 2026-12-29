#!/usr/bin/env python3
"""Build the $8,000/week niche decision matrix from the recorded datasets.

Inputs (all in research/data/):
  niche-dataset.json              curated niche facts + analyst scores
  demand-signal.json              autocomplete demand proxy (collect_research_data.py)
  creator-connections-2026-11.json Creator Connections bonus stats by category
  ../../agent/data/commission_rates_us.json  standard Associates rates (US, Dec 2026)

Outputs:
  niche-matrix.csv / niche-matrix.md / niche-matrix.json

Every assumption is explicit so the numbers can be audited and re-run:
  TARGET_MONTH = 8000 * 52 / 12 = 34,666.67 USD
  PAGEVIEW_TO_AMAZON_CLICK = 0.25 (25% of pageviews click an Amazon link)
  CLICK_TO_ORDER = 0.035 (3.5% of Amazon clicks become qualifying orders)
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
CLICK_CTR = 0.25
CONVERSION = 0.035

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

        def need(commission: float) -> tuple[float, float, float]:
            sales = TARGET_MONTH / commission if commission else float("inf")
            clicks = sales / CONVERSION
            pv = clicks / CLICK_CTR
            return sales, clicks, pv

        s_b, c_b, p_b = need(com_base)
        s_c, c_c, p_c = need(com_cc)

        d = demand.get(nid, {})
        sugg = d.get("suggestion_count", 0)
        comm_share = d.get("commercial_share", 0.0)
        liquidity = min(1.0, cc_cat.get("with_any_sales_pct", 0) / 40.0)
        conf = (CONF.get(n.get("category_confidence", "medium"), 0.6) + CONF.get(n.get("price_confidence", "medium"), 0.6)) / 2
        traffic_ease = min(1.0, 20000.0 / p_c) if p_c else 0.0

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
            "sales_mo_cc": round(s_c),
            "clicks_mo_cc": round(c_c),
            "pageviews_mo_cc": round(p_c),
            "pageviews_mo_base": round(p_b),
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

    # JSON
    (DATA / "niche-matrix.json").write_text(
        json.dumps({
            "target_week_usd": TARGET_WEEK,
            "target_month_usd": round(TARGET_MONTH, 2),
            "assumptions": {"pageview_to_amazon_click": CLICK_CTR, "click_to_order": CONVERSION},
            "scoring": "score = 100*(0.40*traffic_ease + 0.15*cc_liquidity + 0.10*demand_proxy + 0.10*buyer_intent/5 + 0.10*content_ease/5 + 0.15*confidence)*(1-0.30*competition); traffic_ease=min(1, 20000/pageviews_mo_cc)",
            "rows": rows,
        }, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    # CSV
    with (DATA / "niche-matrix.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    # Markdown
    lines = [
        "# Niche decision matrix — path to $8,000/week",
        "",
        f"Generated from the recorded datasets on {dataset['meta']['created']} (rerun: `python3 scripts/build_niche_matrix.py`).",
        "",
        f"- Target: **${TARGET_WEEK:,.0f}/week = ${TARGET_MONTH:,.0f}/month**",
        f"- Assumptions: {CLICK_CTR:.0%} of pageviews click an Amazon link; {CONVERSION:.1%} of clicks become orders.",
        "- `base` = standard Associates link rate only; `with CC` = base + Creator Connections median bonus for that category (not guaranteed on every sale).",
        "- Scores are a weighted decision aid (weights in `niche-matrix.json`), not a prediction. Confidence flags uncertainty in category mapping / price.",
        "",
        "| # | Niche | Base % | CC % | Eff % | $/sale base | $/sale CC | Sales/mo CC | Clicks/mo CC | Pageviews/mo CC | Pageviews/mo base | Conf | Comp | Score |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['rank']} | {r['niche']} | {r['base_rate_pct']:.1f} | {r['cc_median_pct']:.1f} | {r['eff_rate_pct']:.1f} | "
            f"${r['commission_base_usd']:.2f} | ${r['commission_cc_usd']:.2f} | {r['sales_mo_cc']:,} | {r['clicks_mo_cc']:,} | "
            f"{r['pageviews_mo_cc']:,} | {r['pageviews_mo_base']:,} | {r['confidence']:.2f} | {r['competition']:.2f} | **{r['score']}** |"
        )
    lines += [
        "",
        "## How to read this",
        "",
        "- **Pageviews/mo CC** is the traffic needed at the target if every sale earned the median Creator Connections bonus. That is the optimistic case.",
        "- **Pageviews/mo base** is the traffic needed with standard Associates rates only. That is the floor scenario.",
        "- **Real life sits between the two** (only campaign ASINs earn the bonus; campaigns have budgets and run out).",
        "- **Confidence** = average of category-mapping confidence and price confidence (high=1, medium=0.6, low=0.3). Verify low/medium rows before deciding.",
        "- Category rates are from `agent/data/commission_rates_us.json` (US standard link, checked 16 Dec 2026). Creator Connections medians are from `creator-connections-2026-11.json` (88,753 campaigns, Oct–Nov 2026).",
        "",
        "## Data still missing before a final decision",
        "",
        "- Real monthly search volumes per keyword (needs a keyword tool or paid API; autocomplete count is only a proxy).",
        "- Live SERP competition (who ranks, how strong their domains are).",
        "- Which brands actually run Creator Connections campaigns in each niche right now (needs an approved Associates account + Creator Stars Bronze).",
        "- Actual Amazon category of uncertain ASINs (projectors, e-bikes, power stations, 3D printers, grills, cold plunge, Cricut).",
        "",
    ]
    (DATA / "niche-matrix.md").write_text("\n".join(lines), encoding="utf-8")

    # Console summary
    print(f"target: ${TARGET_WEEK:,.0f}/week = ${TARGET_MONTH:,.0f}/month  (click {CLICK_CTR:.0%}, conv {CONVERSION:.1%})\n")
    print(f"{'#':>2}  {'niche':<42} {'base%':>5} {'cc%':>5} {'eff%':>5} {'$/CC':>8} {'pv/mo CC':>9} {'pv/mo base':>10} {'conf':>4} {'score':>5}")
    for r in rows:
        print(f"{r['rank']:>2}  {r['niche'][:42]:<42} {r['base_rate_pct']:>5.1f} {r['cc_median_pct']:>5.1f} {r['eff_rate_pct']:>5.1f} "
              f"{r['commission_cc_usd']:>8.2f} {r['pageviews_mo_cc']:>9,} {r['pageviews_mo_base']:>10,} {r['confidence']:>4.2f} {r['score']:>5.1f}")
    print(f"\nWrote {DATA / 'niche-matrix.md'} , niche-matrix.csv , niche-matrix.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
