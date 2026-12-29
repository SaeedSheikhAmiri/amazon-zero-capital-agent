from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import quote

from .config import Config, ensure_workspace, workspace_dir

ASIN_RE = re.compile(r"^[A-Z0-9]{10}$")
URL_ASIN_RE = re.compile(r"/(?:dp|gp/product|gp/aw/d)/([A-Za-z0-9]{10})")
PLACEHOLDER_ASINS = {"B0EXAMPLE1", "B0EXAMPLE2", "B0EXAMPLE3", "B0EXAMPLE4", "B0EXAMPLE5"}


def parse_asin(text: str) -> str:
    """Accept a bare ASIN, an Amazon product URL, or 'ASIN ...' text."""
    text = (text or "").strip()
    if not text:
        raise ValueError("Empty ASIN input")
    m = URL_ASIN_RE.search(text)
    if m:
        asin = m.group(1).upper()
    else:
        token = text.split()[0].strip().upper()
        asin = token
    if not ASIN_RE.match(asin):
        raise ValueError(
            f"Could not parse a 10-character ASIN from '{text}'. "
            "Paste the product URL (…/dp/B0XXXXXXXX) or the ASIN itself."
        )
    return asin


def affiliate_url(asin: str, tracking_id: str, marketplace: str = "amazon.com", subid: str | None = None) -> str:
    base = f"https://www.{marketplace}/dp/{asin}"
    params = []
    if tracking_id:
        params.append(f"tag={quote(tracking_id, safe='-')}")
    if subid:
        params.append(f"ascsubtag={quote(subid, safe='')}")
    return base + ("?" + "&".join(params) if params else "")


def is_placeholder(product: dict) -> bool:
    return bool(product.get("placeholder")) or product.get("asin", "").upper() in PLACEHOLDER_ASINS


def products_path(ws: Path | None = None) -> Path:
    return (ws or workspace_dir()) / "products.json"


def load_products(ws: Path | None = None) -> list[dict]:
    path = products_path(ws)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_products(products: list[dict], ws: Path | None = None) -> None:
    ws = ensure_workspace(ws)
    products_path(ws).write_text(json.dumps(products, ensure_ascii=False, indent=2), encoding="utf-8")


def add_product(
    asin_or_url: str,
    title: str,
    niche: str = "",
    price: float | None = None,
    notes: str = "",
    placeholder: bool = False,
    ws: Path | None = None,
) -> dict:
    asin = parse_asin(asin_or_url)
    products = load_products(ws)
    product = {
        "asin": asin,
        "title": title.strip(),
        "niche": niche.strip().lower(),
        "price_usd": price,
        "notes": notes.strip(),
        "placeholder": placeholder or asin in PLACEHOLDER_ASINS,
        "added": date.today().isoformat(),
    }
    for i, existing in enumerate(products):
        if existing["asin"] == asin:
            products[i] = {**existing, **product}
            save_products(products, ws)
            return products[i]
    products.append(product)
    save_products(products, ws)
    return product


def products_for_niche(niche: str, ws: Path | None = None) -> list[dict]:
    niche = (niche or "").strip().lower()
    return [p for p in load_products(ws) if (p.get("niche", "").lower() == niche or not niche)]


def product_link(product: dict, cfg: Config, subid: str | None = None) -> str | None:
    """Affiliate link for a real product; None for placeholders (never fake a link)."""
    if is_placeholder(product):
        return None
    return affiliate_url(product["asin"], cfg.tracking_id, cfg.marketplace, subid)


def seed_example_products(ws: Path | None = None) -> int:
    """Write clearly-marked placeholder products so `run` works before real ASINs are added."""
    path = products_path(ws)
    if path.exists():
        return 0
    examples = [
        {"asin": "B0EXAMPLE1", "title": "Example product: chef's knife (replace me)", "niche": "kitchen",
         "price_usd": 45, "notes": "placeholder", "placeholder": True, "added": date.today().isoformat()},
        {"asin": "B0EXAMPLE2", "title": "Example product: cutting board (replace me)", "niche": "kitchen",
         "price_usd": 30, "notes": "placeholder", "placeholder": True, "added": date.today().isoformat()},
        {"asin": "B0EXAMPLE3", "title": "Example product: luxury serum (replace me)", "niche": "luxury_beauty",
         "price_usd": 85, "notes": "placeholder", "placeholder": True, "added": date.today().isoformat()},
        {"asin": "B0EXAMPLE4", "title": "Example product: car detailing kit (replace me)", "niche": "automotive",
         "price_usd": 40, "notes": "placeholder", "placeholder": True, "added": date.today().isoformat()},
    ]
    save_products(examples, ws)
    return len(examples)
