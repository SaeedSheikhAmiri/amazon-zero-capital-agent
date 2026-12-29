from __future__ import annotations

import json
from pathlib import Path

from .config import DATA_DIR


def load_rate_table(path: Path | None = None) -> dict:
    path = path or (DATA_DIR / "commission_rates_us.json")
    return json.loads(path.read_text(encoding="utf-8"))


def rate_for(category: str, table: dict | None = None) -> float:
    table = table or load_rate_table()
    rates = table["rates"]
    if category not in rates:
        known = ", ".join(sorted(rates))
        raise KeyError(f"Unknown category '{category}'. Known categories: {known}")
    return float(rates[category])


def label_for(category: str, table: dict | None = None) -> str:
    table = table or load_rate_table()
    return table.get("labels", {}).get(category, category)
