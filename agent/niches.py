from __future__ import annotations

import json
from pathlib import Path

from .commissions import load_rate_table, rate_for
from .config import DATA_DIR

DEFAULT_CTR = 0.20
DEFAULT_CONVERSION = 0.035
COMPETITION_PENALTY = 0.6


def load_candidates(path: Path | None = None) -> tuple[list[dict], dict]:
    """Return (niches, assumptions) from a JSON file or the bundled sample."""
    path = path or (DATA_DIR / "niche_candidates.json")
    raw = json.loads(path.read_text(encoding="utf-8"))
    niches = raw.get("niches", raw if isinstance(raw, list) else [])
    assumptions = raw.get("assumptions", {}) if isinstance(raw, dict) else {}
    return niches, assumptions


def evaluate_niche(
    niche: dict,
    rate_table: dict | None = None,
    ctr: float = DEFAULT_CTR,
    conversion: float = DEFAULT_CONVERSION,
) -> dict:
    """Score one niche. All estimates are deliberately simple and transparent."""
    rate = rate_for(niche["category"], rate_table)
    price = float(niche["avg_price_usd"])
    searches = float(niche["monthly_searches"])
    competition = float(niche.get("competition", 0.5))
    intent = float(niche.get("buyer_intent", 4.0))
    ease = float(niche.get("content_ease", 3.0))

    commission_per_sale = price * rate
    est_clicks = searches * ctr
    est_sales = est_clicks * conversion
    est_monthly = est_sales * commission_per_sale

    difficulty = competition
    score = est_monthly * (intent / 5.0) * (ease / 5.0) * (1.0 - COMPETITION_PENALTY * difficulty)

    sales_for_100 = (100.0 / commission_per_sale) if commission_per_sale else float("inf")
    clicks_for_100 = sales_for_100 / conversion if conversion else float("inf")

    if difficulty >= 0.7:
        difficulty_label = "high"
    elif difficulty >= 0.5:
        difficulty_label = "medium"
    else:
        difficulty_label = "low"

    return {
        "name": niche["name"],
        "category": niche["category"],
        "rate_pct": round(rate * 100, 2),
        "avg_price_usd": price,
        "monthly_searches": int(searches),
        "competition": competition,
        "difficulty": difficulty_label,
        "buyer_intent": intent,
        "content_ease": ease,
        "commission_per_sale": round(commission_per_sale, 2),
        "est_clicks": int(round(est_clicks)),
        "est_sales": round(est_sales, 1),
        "est_monthly_usd": round(est_monthly, 2),
        "sales_for_100_usd": round(sales_for_100, 1) if sales_for_100 != float("inf") else None,
        "clicks_for_100_usd": int(round(clicks_for_100)) if clicks_for_100 != float("inf") else None,
        "score": round(score, 2),
        "notes": niche.get("notes", ""),
    }


def rank_niches(
    niches: list[dict],
    rate_table: dict | None = None,
    ctr: float = DEFAULT_CTR,
    conversion: float = DEFAULT_CONVERSION,
) -> list[dict]:
    rows = [evaluate_niche(n, rate_table, ctr, conversion) for n in niches]
    rows.sort(key=lambda r: r["score"], reverse=True)
    return rows


def format_table(rows: list[dict]) -> str:
    headers = ["#", "niche", "cat", "rate%", "price$", "com/sale$", "sales/100$", "clicks/100$", "est$/mo", "diff", "score"]
    body = []
    for i, r in enumerate(rows, 1):
        body.append([
            str(i),
            r["name"],
            r["category"],
            f"{r['rate_pct']:.1f}",
            f"{r['avg_price_usd']:.0f}",
            f"{r['commission_per_sale']:.2f}",
            f"{r['sales_for_100_usd']}" if r["sales_for_100_usd"] is not None else "n/a",
            f"{r['clicks_for_100_usd']}" if r["clicks_for_100_usd"] is not None else "n/a",
            f"{r['est_monthly_usd']:.0f}",
            r["difficulty"],
            f"{r['score']:.1f}",
        ])
    widths = [len(h) for h in headers]
    for line in body:
        for i, cell in enumerate(line):
            widths[i] = max(widths[i], len(cell))

    def fmt(cells):
        out = []
        for i, cell in enumerate(cells):
            if i == 1:
                out.append(cell.ljust(widths[i]))
            elif i == 0:
                out.append(cell.rjust(widths[i]))
            else:
                out.append(cell.rjust(widths[i]))
        return "  ".join(out).rstrip()

    sep = "  ".join("-" * w for w in widths)
    return "\n".join([fmt(headers), sep] + [fmt(line) for line in body])
