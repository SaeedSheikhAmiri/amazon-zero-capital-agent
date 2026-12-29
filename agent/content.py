from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

from .commissions import label_for, load_rate_table, rate_for
from .config import PROMPTS_DIR, Config, ensure_workspace, workspace_dir
from .products import is_placeholder, product_link

DISCLOSURE = "As an Amazon Associate I earn from qualifying purchases."
AFFILIATE_TAG = "affiliate"
CURRENT_YEAR = date.today().year


class ContentError(RuntimeError):
    pass


def slugify(text: str) -> str:
    text = (text or "").lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return re.sub(r"-{2,}", "-", text).strip("-")[:80] or "article"


def parse_front_matter(text: str) -> tuple[dict, str]:
    """Parse a tiny YAML-ish front matter block (key: value lines only)."""
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    if lines[0].strip() != "---":
        return {}, text
    meta: dict = {}
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
        if ":" in lines[i]:
            key, value = lines[i].split(":", 1)
            meta[key.strip()] = value.strip()
    if end is None:
        return {}, text
    return meta, "\n".join(lines[end + 1 :]).lstrip("\n")


def dump_front_matter(meta: dict, body: str) -> str:
    lines = ["---"]
    for key in ("title", "description", "slug", "keyword", "niche", "updated"):
        if meta.get(key) not in (None, ""):
            lines.append(f"{key}: {meta[key]}")
    for key, value in meta.items():
        if key not in {"title", "description", "slug", "keyword", "niche", "updated"} and value not in (None, ""):
            lines.append(f"{key}: {value}")
    lines.append("---")
    return "\n".join(lines) + "\n\n" + body.strip() + "\n"


def strip_markdown(text: str) -> str:
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[#>*_`|]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def make_description(body: str, limit: int = 155) -> str:
    text = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
    text = re.sub(r"^\s*#\s+.*$", " ", text, count=1, flags=re.M)
    text = re.sub(r"^[ \t]*>[ \t]*As an Amazon Associate.*$", " ", text, flags=re.M)
    text = strip_markdown(text)
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",.;:")
    return cut + "…"


def extract_title(body: str, fallback: str) -> tuple[str, str]:
    lines = body.strip().splitlines()
    if lines and lines[0].startswith("# "):
        return lines[0][2:].strip(), "\n".join(lines[1:]).lstrip("\n")
    return fallback, body.strip()


def ensure_disclosure(body: str) -> str:
    if DISCLOSURE in body:
        return body
    lines = body.strip().splitlines()
    if lines and lines[0].startswith("# "):
        return "\n".join([lines[0], "", f"> {DISCLOSURE}", ""] + lines[1:])
    return f"> {DISCLOSURE}\n\n{body.strip()}"


# ---------------------------------------------------------------------------


def _niche_lookup(niche: str) -> dict:
    """Find a display name/category for a niche key. Falls back to the key itself."""
    raw = json.loads((Path(__file__).resolve().parent / "data" / "niche_candidates.json").read_text(encoding="utf-8"))
    key = (niche or "").strip().lower()
    for item in raw.get("niches", []):
        if key == item["name"].lower() or key == item["category"].lower() or key in item["name"].lower():
            return {"name": item["name"], "category": item["category"]}
    return {"name": niche or "general products", "category": "other"}


def _product_cards(products: list[dict], cfg: Config) -> str:
    if not products:
        return "(No products supplied. Do not invent products; write the article as a general buying guide without specific product recommendations.)"
    cards = []
    for i, p in enumerate(products, 1):
        link = product_link(p, cfg)
        price = f"${p['price_usd']}" if p.get("price_usd") not in (None, "") else "not provided"
        if link:
            link_line = link
        else:
            link_line = "PLACEHOLDER — no link; do not recommend; say real picks still need to be added"
        card = (
            f"{i}. Name: {p['title']}\n"
            f"   ASIN: {p['asin']}\n"
            f"   Affiliate link: {link_line}\n"
            f"   Approx. price: {price}\n"
            f"   My notes: {p.get('notes') or 'none'}"
        )
        cards.append(card)
    return "\n".join(cards)


def build_messages(keyword: str, niche: str, products: list[dict], cfg: Config) -> list[dict]:
    info = _niche_lookup(niche)
    table = load_rate_table()
    category = info["category"]
    try:
        rate_pct = round(rate_for(category, table) * 100, 1)
        category_label = label_for(category, table)
    except KeyError:
        category_label, rate_pct = category, 0
    system = (PROMPTS_DIR / "article_system.md").read_text(encoding="utf-8")
    user = (PROMPTS_DIR / "article_user.md").read_text(encoding="utf-8").format(
        keyword=keyword,
        year=CURRENT_YEAR,
        niche_name=info["name"],
        category_label=category_label,
        rate_pct=rate_pct,
        site_name=cfg.site_name,
        site_url=cfg.site_url,
        product_cards=_product_cards(products, cfg),
    )
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def call_llm(cfg: Config, messages: list[dict], timeout: int = 180) -> str:
    """OpenAI-compatible chat completions call using only the standard library."""
    if not cfg.llm_model:
        raise ContentError(
            "No LLM model configured. Set one with:\n"
            "  python -m agent init --llm-model <model> --llm-base-url <url>\n"
            "or run the draft without --llm to get an editable skeleton."
        )
    api_key = os.environ.get(cfg.llm_api_key_env, "")
    url = cfg.llm_base_url.rstrip("/") + "/chat/completions"
    local = "localhost" in url or "127.0.0.1" in url
    if not api_key and not local:
        raise ContentError(
            f"Environment variable {cfg.llm_api_key_env} is empty. Export your API key first "
            f"(e.g. export {cfg.llm_api_key_env}=...), or use a local endpoint such as Ollama."
        )
    payload = {"model": cfg.llm_model, "messages": messages, "temperature": 0.6}
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise ContentError(f"LLM request failed: HTTP {exc.code} — {detail}") from exc
    except urllib.error.URLError as exc:
        raise ContentError(f"LLM request failed: {exc.reason}") from exc
    try:
        content = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise ContentError(f"Unexpected LLM response shape: {str(data)[:300]}") from exc
    content = (content or "").strip()
    if content.startswith("```"):
        content = re.sub(r"^```[a-zA-Z]*\n?", "", content)
        content = re.sub(r"\n?```\s*$", "", content)
    return content.strip()


# ---------------------------------------------------------------------------


def offline_skeleton(keyword: str, niche: str, products: list[dict], cfg: Config) -> str:
    """A structured, publish-safe draft frame the human can fill in (not finished prose)."""
    info = _niche_lookup(niche)
    title = keyword.strip().title() if keyword else f"Best {info['name'].title()}"
    rows = []
    for p in products:
        link = product_link(p, cfg)
        name = p["title"]
        label = f"[{name}]({link})" if link else f"{name} *(placeholder — replace with a real product)*"
        rows.append(f"| Pick {len(rows) + 1} | {label} | *best for …* |")
    table = "\n".join(rows) if rows else "| — | *add real products with `products add`* | — |"
    sections = []
    for p in products:
        link = product_link(p, cfg)
        name = p["title"]
        heading = f"[{name}]({link})" if link else f"{name} *(placeholder — replace with a real product)*"
        sections.append(
            f"### {heading}\n\n*Why it made the list (2–3 sentences based on facts you verified).*\n\n"
            "- **Pros:** …\n- **Cons / who it is not for:** …\n- **Verdict:** …"
        )
    reviews = "\n\n".join(sections) if sections else "### Product reviews\n\n*Add products, then rewrite this section.*"
    return f"""# {title}

> {DISCLOSURE}

<!-- DRAFT SKELETON — this is a frame, not finished copy. Fill every "…" with verified facts, or regenerate with `content draft --llm`. Do not publish until a human has reviewed it. -->

*Opening: 2–3 sentences that state who this guide is for and what problem it solves.*

## Quick picks

| Pick | Product | Best for |
|---|---|---|
{table}

## How we picked

*Briefly describe your selection criteria (use, materials, value, ease of cleaning, warranty). Do not claim hands-on testing you did not do.*

## Reviews

{reviews}

## What to look for

*Buying guide: 3–5 short subsections with the criteria that actually matter for this category.*

## FAQ

### Is the most expensive option worth it?
*Short, honest answer.*

### What should I check before buying?
*Short, honest answer.*

### Which option is best for a beginner?
*Short, honest answer.*
"""


def save_article(
    ws: Path,
    slug: str,
    title: str,
    body: str,
    keyword: str,
    niche: str,
    *,
    description: str | None = None,
) -> Path:
    ws = ensure_workspace(ws)
    body = ensure_disclosure(body)
    if not body.lstrip().startswith("# "):
        body = f"# {title}\n\n{body}"
    meta = {
        "title": title,
        "description": description or make_description(body),
        "slug": slug,
        "keyword": keyword,
        "niche": niche,
        "updated": date.today().isoformat(),
    }
    path = ws / "articles" / f"{slug}.md"
    path.write_text(dump_front_matter(meta, body), encoding="utf-8")
    return path


def write_brief(ws: Path, keyword: str, niche: str, products: list[dict], cfg: Config, slug: str | None = None) -> Path:
    ws = ensure_workspace(ws)
    slug = slug or slugify(keyword)
    info = _niche_lookup(niche)
    lines = [
        f"# Content brief — {keyword}",
        "",
        f"- **Slug:** `{slug}`",
        f"- **Target keyword:** {keyword}",
        f"- **Niche:** {info['name']}",
        f"- **URL when published:** {cfg.site_origin}/{slug}.html",
        "- **Target length:** 900–1400 words",
        "- **Search intent:** commercial investigation (reader is about to buy)",
        "",
        "## Outline",
        "1. H1 title with the keyword + disclosure blockquote",
        "2. Intro (who this is for, what changes after reading)",
        "3. Quick picks comparison table (3–5 products)",
        "4. How we picked (selection criteria, honest sourcing statement)",
        "5. Reviews: one H3 per product with pros, cons, who it is not for",
        "6. What to look for (buying guide, 3–5 subsections)",
        "7. FAQ (3 questions from 'People also ask')",
        "",
        "## Products in this brief",
    ]
    if products:
        for p in products:
            warn = " — ⚠️ placeholder, replace with a real ASIN" if is_placeholder(p) else ""
            lines.append(f"- `{p['asin']}` {p['title']} ({'$' + str(p['price_usd']) if p.get('price_usd') else 'price n/a'}){warn}")
    else:
        lines.append("- _none yet — add with `products add <amazon-url> --title \"...\" --niche ...`_")
    lines += [
        "",
        "## Compliance checklist",
        "- [ ] Disclosure appears near the top and in the footer",
        "- [ ] No manually written prices, star ratings, or review counts",
        "- [ ] Every claim about a product is true and verifiable",
        "- [ ] Affiliate links use only the tracking ID from config",
        "- [ ] A human has read and edited the final text before publishing",
        "",
        "## Next commands",
        "```bash",
        f"python -m agent content draft \"{keyword}\" --niche {niche} --slug {slug}" + " --llm",
        "python -m agent site build",
        "```",
    ]
    path = ws / "briefs" / f"{slug}.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def draft_article(
    ws: Path,
    cfg: Config,
    keyword: str,
    niche: str,
    slug: str | None = None,
    use_llm: bool = False,
    products: list[dict] | None = None,
) -> tuple[Path, bool]:
    """Create an article file. Returns (path, used_llm)."""
    ws = ensure_workspace(ws)
    slug = slug or slugify(keyword)
    from .products import load_products

    if products is None:
        products = [p for p in load_products(ws) if p.get("niche", "").lower() == niche.lower()]
    title = " ".join(w.title() for w in keyword.split())
    if use_llm:
        raw = call_llm(cfg, build_messages(keyword, niche, products, cfg))
        if not raw.strip():
            raise ContentError("The LLM returned an empty response.")
        llm_title, _ = extract_title(raw, title)
        path = save_article(ws, slug, llm_title, raw, keyword, niche)
        return path, True
    body = offline_skeleton(keyword, niche, products, cfg)
    path = save_article(ws, slug, title, body, keyword, niche)
    return path, False


RISKY_CLAIMS_RE = re.compile(r"\b(cures?|clinically proven|guaranteed|miracle|best ever)\b", re.IGNORECASE)
_PRICE_RE = re.compile(r"\$\s?\d")


def qa_article(meta: dict, body: str, cfg: Config) -> dict:
    """Automated pre-publish checks. Errors block publishing; warnings are for the human."""
    errors: list[str] = []
    warnings: list[str] = []

    if DISCLOSURE not in body:
        errors.append("missing affiliate disclosure")
    if not body.lstrip().startswith("# "):
        errors.append("missing H1 title")
    if "DRAFT SKELETON" in body or "placeholder — replace" in body:
        errors.append("unfinished draft skeleton or placeholder product left in the article")

    words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-]*", strip_markdown(body)))
    if words < 300:
        errors.append(f"too short ({words} words; aim for 900–1400)")
    elif words < 700:
        warnings.append(f"short ({words} words; aim for 900–1400)")

    links = re.findall(r"\[[^\]]+\]\((https?://[^)\s]+)\)", body)
    amazon_links = [link for link in links if "amazon." in link]
    if not amazon_links:
        warnings.append("no Amazon affiliate links found")
    elif not cfg.tracking_id:
        warnings.append("tracking ID is not set — links will not earn commission")
    else:
        missing = [link for link in amazon_links if f"tag={cfg.tracking_id}" not in link]
        if missing:
            errors.append(f"{len(missing)} Amazon link(s) do not contain your tracking ID")

    if _PRICE_RE.search(body):
        warnings.append("contains a stated price — verify it on the product page or remove it")
    risky = sorted({m.lower() for m in RISKY_CLAIMS_RE.findall(body)})
    if risky:
        warnings.append("risky claim words: " + ", ".join(risky))

    return {"ok": not errors, "errors": errors, "warnings": warnings, "words": words, "links": len(amazon_links)}


def list_articles(ws: Path | None = None) -> list[dict]:
    ws = ws or workspace_dir()
    items = []
    for path in sorted((ws / "articles").glob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        if not meta.get("slug"):
            meta["slug"] = path.stem
        items.append({"meta": meta, "body": body, "path": path})
    items.sort(key=lambda x: (x["meta"].get("updated", ""), x["meta"].get("title", "")), reverse=True)
    return items
