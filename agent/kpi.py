from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from .config import workspace_dir


def kpi_path(ws: Path | None = None) -> Path:
    return (ws or workspace_dir()) / "kpi.jsonl"


def add_entry(
    clicks: int,
    orders: int,
    commission: float,
    day: str | None = None,
    note: str = "",
    ws: Path | None = None,
) -> dict:
    if clicks < 0 or orders < 0 or commission < 0:
        raise ValueError("clicks, orders and commission must be non-negative")
    if day and len(day) != 10:
        raise ValueError("date must be YYYY-MM-DD")
    entry = {
        "date": day or date.today().isoformat(),
        "clicks": int(clicks),
        "orders": int(orders),
        "commission": round(float(commission), 2),
        "note": note,
    }
    path = kpi_path(ws)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def load_entries(ws: Path | None = None) -> list[dict]:
    path = kpi_path(ws)
    if not path.exists():
        return []
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            entries.append(json.loads(line))
    return entries


def summarize(entries: list[dict]) -> dict:
    clicks = sum(e["clicks"] for e in entries)
    orders = sum(e["orders"] for e in entries)
    commission = sum(e["commission"] for e in entries)
    return {
        "days": len({e["date"] for e in entries}),
        "clicks": clicks,
        "orders": orders,
        "commission": round(commission, 2),
        "conversion_pct": round(orders / clicks * 100, 2) if clicks else 0.0,
        "epc": round(commission / clicks, 4) if clicks else 0.0,
        "avg_order_commission": round(commission / orders, 2) if orders else 0.0,
    }


def report_text(entries: list[dict], month: str | None = None) -> str:
    if month:
        entries = [e for e in entries if e["date"].startswith(month)]
    s = summarize(entries)
    title = f"KPI report — {month}" if month else "KPI report — all time"
    return (
        f"{title}\n"
        f"  days tracked:      {s['days']}\n"
        f"  clicks:            {s['clicks']}\n"
        f"  orders:            {s['orders']}\n"
        f"  commission:        ${s['commission']:.2f}\n"
        f"  conversion rate:   {s['conversion_pct']:.2f}%  (orders / clicks)\n"
        f"  EPC:               ${s['epc']:.4f}  (commission / click)\n"
        f"  avg commission:    ${s['avg_order_commission']:.2f}  (per order)\n"
    )
