from __future__ import annotations

import json
import urllib.parse
import urllib.request
from pathlib import Path

from .config import workspace_dir
from .content import list_articles, slugify

SUGGEST_URLS = {
    "google": "https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us&q={q}",
    "youtube": "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&gl=us&q={q}",
}

OFFLINE_PATTERNS = [
    "best {seed}",
    "best {seed} for home",
    "best {seed} under $50",
    "best {seed} under $100",
    "best {seed} 2026",
    "{seed} review",
    "best {seed} for beginners",
]

COMMERCIAL_WORDS = (
    "best", "top ", "review", "reviews", "vs", "versus", "comparison", "compare",
    "under $", "under 50", "under 100", "buy", "worth", "for the money", "for home",
    "for beginners", "for small", "on amazon",
)
INFO_WORDS = ("how to", "what is", "why ", "ideas", "tips", "guide", "meaning")

USER_AGENT = "Mozilla/5.0 (compatible; amazon-zero-capital-agent/0.2)"


def fetch_suggestions(query: str, source: str = "google", timeout: int = 8) -> list[str]:
    url = SUGGEST_URLS[source].format(q=urllib.parse.quote(query))
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    if isinstance(data, list) and len(data) > 1 and isinstance(data[1], list):
        return [str(x).strip().lower() for x in data[1] if str(x).strip()]
    return []


def classify(keyword: str, suggestion_rank: int | None = None) -> tuple[str, float]:
    k = keyword.lower().strip()
    if any(w in k for w in INFO_WORDS) and not any(w in k for w in ("best", "review", "vs", "top ")):
        intent, score = "informational", 0.2
    elif any(w in k for w in COMMERCIAL_WORDS):
        intent, score = "commercial", 1.0
    else:
        intent, score = "other", 0.45
    words = len(k.split())
    if intent == "informational":
        score += min(max(words - 2, 0) * 0.03, 0.15)
        return intent, round(score, 3)
    score += min(max(words - 2, 0) * 0.12, 0.6)
    if "best" in k or k.startswith("top "):
        score += 0.25
    if "under" in k or " for " in k or " with " in k:
        score += 0.15
    if "near me" in k or "reddit" in k:
        score -= 0.2
    if suggestion_rank is not None and suggestion_rank < 10:
        score += 0.15 * (1 - suggestion_rank / 10)
    return intent, round(max(score, 0.0), 3)


def offline_variants(seed: str) -> list[str]:
    return [p.format(seed=seed.strip().lower()) for p in OFFLINE_PATTERNS]


def expand(
    seed: str,
    sources: tuple[str, ...] = ("google", "youtube"),
    limit: int = 40,
    timeout: int = 8,
    online: bool = True,
) -> tuple[list[dict], list[str]]:
    """Expand one seed into scored keyword ideas. Returns (keywords, notes)."""
    seed = seed.strip().lower()
    notes: list[str] = []
    raw: dict[str, dict] = {}

    def add(keyword: str, source: str, rank: int) -> None:
        keyword = keyword.strip().lower()
        if len(keyword) < 3 or keyword == seed:
            return
        entry = raw.setdefault(keyword, {"keyword": keyword, "sources": [], "ranks": {}})
        if source not in entry["sources"]:
            entry["sources"].append(source)
        entry["ranks"][source] = min(entry["ranks"].get(source, 99), rank)

    if online:
        for source in sources:
            try:
                suggestions = fetch_suggestions(seed, source, timeout=timeout)
                for i, kw in enumerate(suggestions[:20]):
                    add(kw, source, i)
            except Exception as exc:  # network errors should not stop the loop
                notes.append(f"{source}: {type(exc).__name__} — {exc}")
    if not raw:
        notes.append("no online suggestions; using offline modifier templates")
        for i, kw in enumerate(offline_variants(seed)):
            add(kw, "offline", i)

    out = []
    for kw, entry in raw.items():
        rank = min(entry["ranks"].values()) if entry["ranks"] else None
        intent, score = classify(kw, rank)
        out.append({
            "keyword": kw,
            "seed": seed,
            "intent": intent,
            "score": score,
            "sources": entry["sources"],
        })
    out.sort(key=lambda x: x["score"], reverse=True)
    return out[:limit], notes


# ---------------------------------------------------------------------------
# Workspace store
# ---------------------------------------------------------------------------


def keywords_path(ws: Path | None = None) -> Path:
    return (ws or workspace_dir()) / "keywords.json"


def load_keywords(ws: Path | None = None) -> list[dict]:
    path = keywords_path(ws)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_keywords(entries: list[dict], ws: Path | None = None) -> None:
    path = keywords_path(ws)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")


def merge_keywords(existing: list[dict], new: list[dict], category: str = "", niche_name: str = "") -> list[dict]:
    by_kw = {e["keyword"]: e for e in existing}
    for item in new:
        entry = by_kw.get(item["keyword"])
        if entry is None:
            entry = dict(item)
            entry["category"] = category or item.get("category", "")
            entry["niche_name"] = niche_name or item.get("niche_name", "")
            by_kw[item["keyword"]] = entry
        else:
            merged_sources = sorted(set(entry.get("sources", [])) | set(item.get("sources", [])))
            entry["sources"] = merged_sources
            entry["score"] = max(entry.get("score", 0), item.get("score", 0))
            entry["intent"] = item.get("intent", entry.get("intent", "other"))
            if category and not entry.get("category"):
                entry["category"] = category
            if niche_name and not entry.get("niche_name"):
                entry["niche_name"] = niche_name
    return sorted(by_kw.values(), key=lambda x: x.get("score", 0), reverse=True)


def mark_covered(entries: list[dict], ws: Path | None = None) -> list[dict]:
    articles = list_articles(ws)
    slugs = {(a["meta"].get("slug") or a["path"].stem) for a in articles}
    kws = {(a["meta"].get("keyword") or "").strip().lower() for a in articles}
    for e in entries:
        e["covered"] = slugify(e["keyword"]) in slugs or e["keyword"].strip().lower() in kws
    return entries


def next_keyword(
    entries: list[dict],
    categories_with_products: set[str] | None = None,
) -> dict | None:
    """Best uncovered commercial keyword; prefers niches that already have real products."""
    candidates = [e for e in entries if not e.get("covered") and e.get("intent") != "informational"]
    if not candidates:
        return None
    if categories_with_products:
        preferred = [e for e in candidates if (e.get("category") or "") in categories_with_products]
        if preferred:
            candidates = preferred
    return sorted(candidates, key=lambda e: e.get("score", 0), reverse=True)[0]
