from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

from . import __version__
from .commissions import load_rate_table
from .config import MARKETPLACES, Config, ensure_workspace, load_dotenv, workspace_dir
from .content import (
    ContentError,
    draft_article,
    list_articles,
    parse_front_matter,
    qa_article,
    slugify,
    write_brief,
)
from .keywords import expand as expand_keywords
from .keywords import load_keywords, mark_covered, merge_keywords, next_keyword, save_keywords
from .kpi import add_entry, load_entries, report_text, summarize
from .niches import DEFAULT_CTR, DEFAULT_CONVERSION, format_table, load_candidates, rank_niches
from .products import (
    add_product,
    is_placeholder,
    load_products,
)
from .publisher import PublishError, deploy_to_github
from .site import build_site

# ---------------------------------------------------------------------------


def _load_cfg(ws: Path) -> Config:
    return Config.load(ws)


def _products_for(ws: Path, niche: str, category: str | None = None) -> list[dict]:
    key = (niche or "").strip().lower()
    cat = (category or "").strip().lower()
    out = []
    for p in load_products(ws):
        pn = (p.get("niche") or "").strip().lower()
        if not pn:
            continue
        if pn == key or (cat and pn == cat) or (key and (pn in key or key in pn)):
            out.append(p)
    return out


def _warn_placeholders(products: list[dict]) -> None:
    n = sum(1 for p in products if is_placeholder(p))
    if n:
        print(
            f"  ! {n} of {len(products)} product(s) are placeholders. "
            "Replace them with real ASINs before publishing: python -m agent products add <amazon-url> --title \"...\""
        )
    if not products:
        print(
            "  ! No products for this niche yet. Add real ones with: "
            "python -m agent products add <amazon-url> --title \"...\" --niche <key>"
        )


def _category_for(niche: str) -> str:
    from .content import _niche_lookup

    return _niche_lookup(niche)["category"]


def _resolve_category(value: str) -> str:
    """Map free text (e.g. a niche name or config value) to a commission-table key."""
    table = load_rate_table()["rates"]
    v = (value or "").strip().lower()
    if v in table:
        return v
    if v:
        niches, _ = load_candidates()
        for n in niches:
            if v in n["name"].lower() or n["category"] == v:
                return n["category"]
    return "other"


def _real_product_categories(ws: Path) -> set[str]:
    return {
        (p.get("niche") or "").strip().lower()
        for p in load_products(ws)
        if p.get("niche") and not is_placeholder(p)
    }


def _qa_all(ws: Path, cfg: Config) -> list[dict]:
    results = []
    for article in list_articles(ws):
        meta = article["meta"]
        slug = meta.get("slug") or article["path"].stem
        qa = qa_article(meta, article["body"], cfg)
        results.append({"slug": slug, "title": meta.get("title", slug), "qa": qa})
    return results


def _print_qa(results: list[dict], only_errors: bool = False) -> None:
    for r in results:
        qa = r["qa"]
        status = "OK  " if qa["ok"] else "FAIL"
        print(f"[{status}] {r['slug']}  ({qa['words']} words, {qa['links']} Amazon link(s))")
        if not only_errors or not qa["ok"]:
            for err in qa["errors"]:
                print(f"       error: {err}")
            for warn in qa["warnings"]:
                print(f"       warn:  {warn}")


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------


def cmd_init(args) -> int:
    ws = workspace_dir()
    existed = (ws / "config.json").exists()
    cfg = _load_cfg(ws) if existed and not args.force else Config()
    changes = {
        "marketplace": args.marketplace,
        "tracking_id": args.tag,
        "site_url": args.site_url,
        "site_name": args.site_name,
        "tagline": args.tagline,
        "niche": args.niche,
        "llm_base_url": args.llm_base_url,
        "llm_model": args.llm_model,
        "llm_api_key_env": args.llm_api_key_env,
        "seed_keywords": args.seed_keywords,
        "github_repo": args.github_repo,
        "github_branch": args.github_branch,
        "github_token_env": args.github_token_env,
        "auto_publish": args.auto_publish,
    }
    cfg.update(ws, **{k: v for k, v in changes.items() if v is not None})
    ensure_workspace(ws)
    env_example = ws / ".env.example"
    if not env_example.exists():
        env_example.write_text(
            "# Copy to .env and fill in. Never commit .env.\nOPENAI_API_KEY=\nGITHUB_TOKEN=\n",
            encoding="utf-8",
        )
    print(("Updated" if existed and not args.force else "Initialized") + f" config: {ws / 'config.json'}")
    print(f"  marketplace: {cfg.marketplace} ({MARKETPLACES.get(cfg.marketplace, {}).get('label', 'custom')})")
    print(f"  tracking ID: {cfg.tracking_id or '(not set yet — set after applying to Associates)'}")
    print(f"  site:        {cfg.site_name} — {cfg.site_url}")
    print("\nNext steps:")
    print("  1. python -m agent eligibility --confirm   (only if you really meet the requirements)")
    print("  2. python -m agent niches rank")
    print("  3. python -m agent run")
    return 0


def cmd_eligibility(args) -> int:
    ws = workspace_dir()
    cfg = _load_cfg(ws)
    if args.confirm:
        cfg.update(ws, eligibility_confirmed=True)
    ws_ok = cfg.site_url and cfg.site_url != "https://example.com"
    articles = list_articles(ws)
    checks = [
        ("You have a real Amazon account in a supported country, in your own name", cfg.eligibility_confirmed),
        ("Tracking ID (tag) is set — only possible after applying to Associates", bool(cfg.tracking_id)),
        ("A real site URL (not the example) is configured", bool(ws_ok)),
        ("At least 10 original articles are ready on the site", len(articles) >= 10),
        ("At least one real (non-placeholder) product is added", any(not is_placeholder(p) for p in load_products(ws))),
    ]
    print("Eligibility checklist")
    for label, ok in checks:
        print(f"  [{'x' if ok else ' '}] {label}")
    print("\nReminders that never become automated: identity verification, tax interview (W-9/W-8BEN),")
    print("bank account in your own name, Amazon's program review, and paying any taxes you owe.")
    if not cfg.eligibility_confirmed:
        print("\nIf all of the above is genuinely true for you, run: python -m agent eligibility --confirm")
    else:
        print("\nHuman-attested eligibility: confirmed. Next: add real products -> draft 10+ articles -> publish -> apply to Associates.")
    return 0


def cmd_niches_rank(args) -> int:
    path = Path(args.file).expanduser() if args.file else None
    niches, assumptions = load_candidates(path)
    ctr = args.ctr if args.ctr is not None else assumptions.get("ctr", DEFAULT_CTR)
    conversion = args.conversion if args.conversion is not None else assumptions.get("conversion", DEFAULT_CONVERSION)
    rows = rank_niches(niches, load_rate_table(), ctr, conversion)
    rows = rows[: args.top] if args.top else rows
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0
    print(f"Assumptions: CTR {ctr:.0%} of searches click, {conversion:.1%} of clicks become orders. Sample data unless --file is given.\n")
    print(format_table(rows))
    print(
        "\nColumns: com/sale$ = commission per order; sales/100$ & clicks/100$ = what $100/month requires;"
        "\nest$/mo = estimated monthly commission at full traffic (upper bound for a brand-new site);"
        "\nscore = est$/mo x intent x content ease x (1 - 0.6 x competition)."
    )
    return 0


def cmd_products_add(args) -> int:
    ws = workspace_dir()
    p = add_product(
        args.asin_or_url,
        title=args.title,
        niche=args.niche,
        price=args.price,
        notes=args.notes,
        placeholder=args.placeholder,
        ws=ws,
    )
    flag = " (placeholder — not linkable)" if is_placeholder(p) else ""
    print(f"Saved {p['asin']}: {p['title']}{flag}")
    return 0


def cmd_products_list(args) -> int:
    ws = workspace_dir()
    products = load_products(ws)
    if args.niche:
        products = [p for p in products if p.get("niche", "").lower() == args.niche.lower()]
    if not products:
        print("No products yet. Add one: python -m agent products add <amazon-url> --title \"...\" --niche kitchen")
        return 0
    for p in products:
        price = f"${p['price_usd']}" if p.get("price_usd") not in (None, "") else "price n/a"
        flag = " [placeholder]" if is_placeholder(p) else ""
        print(f"{p['asin']}  {price:>10}  {p.get('niche') or '-':<16} {p['title']}{flag}")
    return 0


def cmd_content_brief(args) -> int:
    ws = workspace_dir()
    cfg = _load_cfg(ws)
    niche = args.niche or cfg.niche or "other"
    products = _products_for(ws, niche, _category_for(niche))
    path = write_brief(ws, args.keyword, niche, products, cfg, slug=args.slug)
    print(f"Brief written: {path}")
    _warn_placeholders(products)
    return 0


def cmd_content_draft(args) -> int:
    ws = workspace_dir()
    cfg = _load_cfg(ws)
    niche = args.niche or cfg.niche or "other"
    products = _products_for(ws, niche, _category_for(niche))
    try:
        path, used_llm = draft_article(ws, cfg, args.keyword, niche, slug=args.slug, use_llm=args.llm, products=products)
    except ContentError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    if used_llm:
        print(f"LLM draft written: {path}")
        print("  Review every sentence before publishing — you are responsible for accuracy.")
    else:
        print(f"Draft skeleton written: {path}")
        print("  This is a fill-in frame, not finished copy. Fill it in, or rerun with --llm.")
    _warn_placeholders(products)
    print("  Next: python -m agent site build")
    return 0


def cmd_site_build(args) -> int:
    ws = workspace_dir()
    cfg = _load_cfg(ws)
    written = build_site(ws, cfg)
    print(f"Built {len(written)} files in {ws / 'dist'}")
    print(f"Preview: open {ws / 'dist' / 'index.html'}")
    if not cfg.site_url or cfg.site_url == "https://example.com":
        print("  ! site_url is still the example — set it with: python -m agent init --site-url https://your-site.example")
    return 0


def cmd_kpi_add(args) -> int:
    ws = workspace_dir()
    try:
        entry = add_entry(args.clicks, args.orders, args.commission, day=args.date, note=args.note or "", ws=ws)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(f"Recorded: {entry}")
    return 0


def cmd_kpi_report(args) -> int:
    ws = workspace_dir()
    entries = load_entries(ws)
    if not entries:
        print("No KPI entries yet. Add one after your first week with traffic:")
        print("  python -m agent kpi add --clicks 40 --orders 2 --commission 4.10")
        return 0
    print(report_text(entries, month=args.month))
    return 0


def cmd_run(args) -> int:
    """One full agent cycle: rank -> brief -> draft -> build site."""
    ws = ensure_workspace(workspace_dir())
    if (ws / "config.json").exists():
        cfg = _load_cfg(ws)
    else:
        cfg = Config()
        cfg.save(ws)
        print(f"No config found; created defaults at {ws / 'config.json'}")

    niches, assumptions = load_candidates()
    ctr = assumptions.get("ctr", DEFAULT_CTR)
    conversion = assumptions.get("conversion", DEFAULT_CONVERSION)
    rows = rank_niches(niches, load_rate_table(), ctr, conversion)

    if args.niche:
        key = args.niche.strip().lower()
        selected = [r for r in rows if key == r["name"].lower() or key == r["category"] or key in r["name"].lower()]
        if not selected:
            print(f"Error: niche '{args.niche}' not found in candidate list.", file=sys.stderr)
            return 1
        selected = selected[:1]
    else:
        selected = rows[: args.top]

    print("Top ranked niches (sample estimates — replace with real keyword data):")
    for i, r in enumerate(rows[:5], 1):
        print(f"  {i}. {r['name']} — score {r['score']} — ~${r['est_monthly_usd']:.0f}/mo at full traffic")
    print()

    for r in selected:
        niche = r["category"]
        keyword = args.keyword if (args.keyword and len(selected) == 1) else f"best {r['name'].lower()}"
        slug = slugify(keyword)
        products = _products_for(ws, niche, r["category"]) or _products_for(ws, r["name"], r["category"])
        if not products and cfg.niche:
            products = _products_for(ws, cfg.niche, _category_for(cfg.niche))
        print(f"-> {r['name']}: keyword '{keyword}'")
        brief = write_brief(ws, keyword, niche, products, cfg, slug=slug)
        print(f"   brief: {brief}")
        try:
            path, used_llm = draft_article(ws, cfg, keyword, niche, slug=slug, use_llm=args.llm, products=products)
        except ContentError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        print(f"   {'LLM draft' if used_llm else 'skeleton'}: {path}")
        _warn_placeholders(products)

    written = build_site(ws, cfg)
    print(f"\nSite rebuilt: {len(written)} files in {ws / 'dist'}")
    return 0


def cmd_keywords_expand(args) -> int:
    ws = ensure_workspace(workspace_dir())
    cfg = _load_cfg(ws)
    category = _resolve_category(args.category or cfg.niche)
    existing = load_keywords(ws)
    new_items: list[dict] = []
    for seed in args.seed:
        items, notes = expand_keywords(seed, limit=args.limit, online=not args.offline)
        for note in notes:
            print(f"  note: {note}")
        new_items.extend(items)
    merged = merge_keywords(existing, new_items, category=category, niche_name=args.niche_name or "")
    merged = mark_covered(merged, ws)
    save_keywords(merged, ws)
    new_kws = {i["keyword"] for i in new_items}
    uncovered = [e for e in merged if e["keyword"] in new_kws and not e.get("covered")]
    uncovered.sort(key=lambda e: e["score"], reverse=True)
    print(f"Researched {len(args.seed)} seed(s) -> {len(new_items)} ideas; stored {len(merged)} total, {sum(1 for e in merged if not e.get('covered'))} uncovered.\n")
    for e in uncovered[: args.limit]:
        print(f"  {e['score']:.2f}  {e['intent']:<13} {e['keyword']}  [{','.join(e['sources'])}]")
    return 0


def cmd_keywords_list(args) -> int:
    ws = workspace_dir()
    entries = mark_covered(load_keywords(ws), ws)
    save_keywords(entries, ws)
    if args.uncovered:
        entries = [e for e in entries if not e.get("covered")]
        entries.sort(key=lambda e: e.get("score", 0), reverse=True)
    if not entries:
        print('No keywords yet. Run: python -m agent keywords expand "chef knife"')
        return 0
    for e in entries[: args.top]:
        flag = "used" if e.get("covered") else "    "
        print(f"  {e.get('score', 0):.2f}  {flag}  {e.get('intent', ''):<13} {e['keyword']}  ({e.get('category') or '-'})")
    return 0


def cmd_content_qa(args) -> int:
    ws = workspace_dir()
    cfg = _load_cfg(ws)
    results = _qa_all(ws, cfg)
    if args.slug:
        results = [r for r in results if r["slug"] == args.slug or slugify(args.slug) == r["slug"]]
        if not results:
            print(f"No article found for slug '{args.slug}'", file=sys.stderr)
            return 1
    if not results:
        print("No articles yet. Draft one: python -m agent content draft \"best chef knife\" --niche kitchen --llm")
        return 0
    _print_qa(results)
    return 1 if any(not r["qa"]["ok"] for r in results) else 0


def cmd_publish(args) -> int:
    ws = workspace_dir()
    cfg = _load_cfg(ws)
    articles = list_articles(ws)
    if not articles:
        print("Error: no articles to publish. Draft some first.", file=sys.stderr)
        return 1
    results = _qa_all(ws, cfg)
    failed = [r for r in results if not r["qa"]["ok"]]
    if failed and not args.force:
        print("Publish blocked — fix these QA errors first (or pass --force):")
        _print_qa(failed)
        return 1

    repo = args.repo or cfg.github_repo
    if args.dry_run:
        written = build_site(ws, cfg)
        print(f"Dry run: site built ({len(written)} files). Would publish {len(articles)} article(s) to {repo or '(no repo configured)'}.")
        return 0
    if not repo:
        print("Error: no GitHub repo configured. Use: python -m agent init --github-repo owner/name", file=sys.stderr)
        return 1
    if "/" not in repo:
        print("Error: --repo must look like owner/name", file=sys.stderr)
        return 1
    token = os.environ.get(cfg.github_token_env, "")
    if not token:
        print(
            f"Error: environment variable {cfg.github_token_env} is empty. "
            "Create a GitHub token and export it (or put it in workspace/.env).",
            file=sys.stderr,
        )
        return 1

    written = build_site(ws, cfg)
    try:
        res = deploy_to_github(ws / "dist", repo, args.branch or cfg.github_branch, token, message=args.message)
    except PublishError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(f"Published {res['files']} files to {repo}@{res['branch']} (commit {res['commit'][:8]})")
    print(f"  Pages: {res['pages']}")
    print(f"  URL:   {res['url']}  (first deploy can take 1–3 minutes)")
    if not cfg.github_repo:
        cfg.update(ws, github_repo=repo)
    if not cfg.site_url or cfg.site_url == "https://example.com":
        print(f"  Next: python -m agent init --site-url {res['url'].rstrip('/')}  then publish again so sitemap matches.")
    return 0


def cmd_auto(args) -> int:
    """Autonomous daily cycle: keyword research -> next keyword -> draft -> QA -> site build -> optional publish."""
    ws = ensure_workspace(workspace_dir())
    if (ws / "config.json").exists():
        cfg = _load_cfg(ws)
    else:
        cfg = Config()
        cfg.save(ws)
        print(f"No config found; created defaults at {ws / 'config.json'}")

    # 1) seeds
    niches, assumptions = load_candidates()
    seeds: list[tuple[str, str, str]] = []
    if args.seed:
        for s in args.seed:
            seeds.append((s, _resolve_category(args.category or cfg.niche), args.category or ""))
    elif cfg.seed_keywords:
        for s in [x.strip() for x in cfg.seed_keywords.split(",") if x.strip()]:
            seeds.append((s, _resolve_category(cfg.niche), ""))
    else:
        rows = rank_niches(
            niches, load_rate_table(),
            assumptions.get("ctr", DEFAULT_CTR), assumptions.get("conversion", DEFAULT_CONVERSION),
        )
        for r in rows[: args.top_seeds]:
            seeds.append((r["name"], r["category"], r["name"]))

    # 2) keyword research (free autocomplete; offline fallback)
    entries = load_keywords(ws)
    for seed, category, niche_name in seeds:
        items, notes = expand_keywords(seed, limit=args.keyword_limit, online=not args.offline)
        for note in notes:
            print(f"  note: {note}")
        entries = merge_keywords(entries, items, category=category, niche_name=niche_name)
        print(f"keywords: '{seed}' -> {len(items)} ideas  (category: {category})")
    entries = mark_covered(entries, ws)
    save_keywords(entries, ws)

    # 3) pick the best uncovered keyword and draft it
    real_cats = _real_product_categories(ws)
    created: list[dict] = []
    for _ in range(max(1, args.max)):
        entries = mark_covered(load_keywords(ws), ws)
        pick = next_keyword(entries, real_cats)
        if pick is None:
            print('No uncovered keyword left. Add seeds: python -m agent keywords expand "your seed"')
            break
        keyword = pick["keyword"]
        category = pick.get("category") or "other"
        niche_name = pick.get("niche_name") or category
        slug = slugify(keyword)
        products = _products_for(ws, niche_name, category) or _products_for(ws, category, category)
        print(f"\n-> drafting: '{keyword}'  (category: {category})")
        write_brief(ws, keyword, niche_name, products, cfg, slug=slug)
        try:
            path, used_llm = draft_article(ws, cfg, keyword, niche_name, slug=slug, use_llm=args.llm, products=products)
        except ContentError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        qa = qa_article(meta, body, cfg)
        print(f"   article: {path}  ({'LLM draft' if used_llm else 'skeleton'})")
        print(f"   QA: {'PASS' if qa['ok'] else 'FAIL'} — {qa['words']} words, {qa['links']} Amazon link(s)")
        for err in qa["errors"]:
            print(f"     error: {err}")
        for warn in qa["warnings"]:
            print(f"     warn:  {warn}")
        _warn_placeholders(products)
        created.append({
            "keyword": keyword, "niche": category, "path": str(path.relative_to(ws)),
            "used_llm": used_llm, "qa_ok": qa["ok"], "errors": qa["errors"],
        })

    # 4) rebuild the site
    written = build_site(ws, cfg)
    print(f"\nSite built: {len(written)} files in {ws / 'dist'}")

    # 5) publish (gated on QA)
    published = False
    if args.publish or cfg.auto_publish:
        all_results = _qa_all(ws, cfg)
        failed = [r for r in all_results if not r["qa"]["ok"]]
        repo = cfg.github_repo
        token = os.environ.get(cfg.github_token_env, "")
        if failed and not args.force:
            print("Publish skipped: the site still has articles that fail QA (unfinished skeletons or errors).")
            _print_qa(failed, only_errors=True)
        elif not repo:
            print("Publish skipped: no GitHub repo configured (python -m agent init --github-repo owner/name).")
        elif not token:
            print(f"Publish skipped: {cfg.github_token_env} is empty.")
        else:
            try:
                res = deploy_to_github(
                    ws / "dist", repo, cfg.github_branch, token,
                    message=f"Publish: {created[-1]['keyword'] if created else 'update'}",
                )
                published = True
                print(f"Published {res['files']} files to {repo}@{res['branch']} — {res['url']} ({res['pages']})")
            except PublishError as exc:
                print(f"Publish failed: {exc}", file=sys.stderr)

    # 6) run log
    record = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "seeds": [s[0] for s in seeds],
        "drafted": created,
        "published": published,
    }
    with (ws / "runs.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    return 0


def cmd_status(args) -> int:
    ws = workspace_dir()
    if not (ws / "config.json").exists():
        print("Workspace not initialized. Run: python -m agent init")
        return 0
    cfg = _load_cfg(ws)
    products = load_products(ws)
    articles = list_articles(ws)
    entries = load_entries(ws)
    s = summarize(entries)
    print(f"amazon-agent v{__version__} — workspace: {ws}")
    print(f"  marketplace:   {cfg.marketplace}")
    print(f"  tracking ID:   {cfg.tracking_id or '(not set)'}")
    print(f"  site:          {cfg.site_name} — {cfg.site_url}")
    print(f"  eligibility:   {'confirmed' if cfg.eligibility_confirmed else 'NOT confirmed'}")
    print(f"  products:      {len(products)} ({sum(1 for p in products if not is_placeholder(p))} real)")
    print(f"  articles:      {len(articles)}")
    kws = mark_covered(load_keywords(ws), ws)
    print(f"  keywords:      {len(kws)} ({sum(1 for k in kws if not k.get('covered'))} uncovered)")
    print(f"  GitHub repo:   {cfg.github_repo or '(not set — publish stays manual)'}")
    print(f"  LLM:           {'configured: ' + cfg.llm_model if cfg.llm_model else 'not configured (offline skeletons only)'}")
    print(f"  KPI:           {s['clicks']} clicks, {s['orders']} orders, ${s['commission']:.2f}, EPC ${s['epc']:.4f}")
    print(f"  site built:    {'yes' if (ws / 'dist' / 'index.html').exists() else 'no'}")
    return 0


# ---------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m agent",
        description="Zero-capital Amazon Associates agent: niche scoring, content drafting, static site, KPI ledger.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("init", help="create or update workspace config")
    p.add_argument("--marketplace", choices=sorted(MARKETPLACES))
    p.add_argument("--tag", help="Associates tracking ID, e.g. yourname-20")
    p.add_argument("--site-url")
    p.add_argument("--site-name")
    p.add_argument("--tagline")
    p.add_argument("--niche")
    p.add_argument("--llm-base-url", help="OpenAI-compatible base URL (OpenAI, Gemini, Groq, Ollama…)")
    p.add_argument("--llm-model")
    p.add_argument("--llm-api-key-env", help="name of the env var holding the API key (default OPENAI_API_KEY)")
    p.add_argument("--seed-keywords", help="comma-separated seeds for `auto` keyword research")
    p.add_argument("--github-repo", help="owner/name of a dedicated public repo for auto-publishing (GitHub Pages)")
    p.add_argument("--github-branch")
    p.add_argument("--github-token-env", help="env var holding the GitHub token (default GITHUB_TOKEN)")
    p.add_argument("--auto-publish", dest="auto_publish", action="store_true", default=None, help="let `auto` publish when QA passes")
    p.add_argument("--no-auto-publish", dest="auto_publish", action="store_false", help="disable auto-publish")
    p.add_argument("--force", action="store_true", help="reset all other settings to defaults")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("eligibility", help="show the eligibility checklist")
    p.add_argument("--confirm", action="store_true", help="attest that you have a real, eligible Amazon account")
    p.set_defaults(func=cmd_eligibility)

    p = sub.add_parser("niches", help="niche research")
    nsub = p.add_subparsers(dest="niches_cmd", required=True)
    q = nsub.add_parser("rank", help="rank niches by transparent unit economics")
    q.add_argument("--file", help="JSON file with your own niche data (see agent/data/niche_candidates.json)")
    q.add_argument("--top", type=int, default=10)
    q.add_argument("--ctr", type=float, help="share of searchers who click (default 0.20)")
    q.add_argument("--conversion", type=float, help="share of clicks that become orders (default 0.035)")
    q.add_argument("--json", action="store_true")
    q.set_defaults(func=cmd_niches_rank)

    p = sub.add_parser("products", help="manage the product catalog")
    psub = p.add_subparsers(dest="products_cmd", required=True)
    q = psub.add_parser("add", help="add a product by Amazon URL or ASIN")
    q.add_argument("asin_or_url")
    q.add_argument("--title", required=True)
    q.add_argument("--niche", default="")
    q.add_argument("--price", type=float)
    q.add_argument("--notes", default="")
    q.add_argument("--placeholder", action="store_true")
    q.set_defaults(func=cmd_products_add)
    q = psub.add_parser("list", help="list products")
    q.add_argument("--niche")
    q.set_defaults(func=cmd_products_list)

    p = sub.add_parser("content", help="briefs and article drafts")
    csub = p.add_subparsers(dest="content_cmd", required=True)
    q = csub.add_parser("brief", help="write a content brief")
    q.add_argument("keyword")
    q.add_argument("--niche", default="")
    q.add_argument("--slug")
    q.set_defaults(func=cmd_content_brief)
    q = csub.add_parser("draft", help="create an article draft (skeleton, or LLM with --llm)")
    q.add_argument("keyword")
    q.add_argument("--niche", default="")
    q.add_argument("--slug")
    q.add_argument("--llm", action="store_true", help="use the configured OpenAI-compatible LLM endpoint")
    q.set_defaults(func=cmd_content_draft)
    q = csub.add_parser("qa", help="run pre-publish QA checks on articles")
    q.add_argument("slug", nargs="?", default=None)
    q.set_defaults(func=cmd_content_qa)

    p = sub.add_parser("keywords", help="free keyword research and keyword store")
    wsub = p.add_subparsers(dest="keywords_cmd", required=True)
    q = wsub.add_parser("expand", help="expand seeds via Google/YouTube autocomplete (offline fallback built in)")
    q.add_argument("seed", nargs="+")
    q.add_argument("--category", help="commission category key (default: config niche, else other)")
    q.add_argument("--niche-name", default="")
    q.add_argument("--limit", type=int, default=30)
    q.add_argument("--offline", action="store_true", help="skip network; use offline modifier templates")
    q.set_defaults(func=cmd_keywords_expand)
    q = wsub.add_parser("list", help="list stored keywords")
    q.add_argument("--uncovered", action="store_true")
    q.add_argument("--top", type=int, default=30)
    q.set_defaults(func=cmd_keywords_list)

    p = sub.add_parser("site", help="static site")
    ssub = p.add_subparsers(dest="site_cmd", required=True)
    q = ssub.add_parser("build", help="build workspace/dist")
    q.set_defaults(func=cmd_site_build)

    p = sub.add_parser("kpi", help="earnings ledger")
    ksub = p.add_subparsers(dest="kpi_cmd", required=True)
    q = ksub.add_parser("add", help="record a period's numbers (from Associates reports)")
    q.add_argument("--clicks", type=int, required=True)
    q.add_argument("--orders", type=int, required=True)
    q.add_argument("--commission", type=float, required=True)
    q.add_argument("--date", help="YYYY-MM-DD (default today)")
    q.add_argument("--note", default="")
    q.set_defaults(func=cmd_kpi_add)
    q = ksub.add_parser("report", help="show totals, conversion rate and EPC")
    q.add_argument("--month", help="YYYY-MM")
    q.set_defaults(func=cmd_kpi_report)

    p = sub.add_parser("run", help="one agent cycle: rank niches, brief + draft, rebuild site")
    p.add_argument("--niche", help="force a niche instead of taking the top-ranked one")
    p.add_argument("--keyword", help="override the target keyword (single niche only)")
    p.add_argument("--top", type=int, default=1, help="how many top niches to draft (default 1)")
    p.add_argument("--llm", action="store_true")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("publish", help="QA-gated build + deploy to GitHub Pages")
    p.add_argument("--repo", help="owner/name (default: config github_repo)")
    p.add_argument("--branch")
    p.add_argument("--message", default="Publish site (amazon-zero-capital-agent)")
    p.add_argument("--force", action="store_true", help="publish even if QA reports errors (not recommended)")
    p.add_argument("--dry-run", action="store_true", help="run QA + build but do not deploy")
    p.set_defaults(func=cmd_publish)

    p = sub.add_parser("auto", help="autonomous cycle: keyword research -> draft -> QA -> build -> optional publish")
    p.add_argument("--seed", action="append", help="seed keyword (repeatable); default: config seeds or top niches")
    p.add_argument("--category", help="commission category for --seed")
    p.add_argument("--top-seeds", type=int, default=2, help="how many top niches to research when no seeds are set")
    p.add_argument("--keyword-limit", type=int, default=30)
    p.add_argument("--max", type=int, default=1, help="how many articles to draft in this cycle")
    p.add_argument("--llm", action="store_true")
    p.add_argument("--publish", action="store_true")
    p.add_argument("--force", action="store_true", help="publish even if QA fails (not recommended)")
    p.add_argument("--offline", action="store_true", help="skip network keyword research")
    p.set_defaults(func=cmd_auto)

    p = sub.add_parser("status", help="workspace overview")
    p.set_defaults(func=cmd_status)

    return parser


def main(argv: list[str] | None = None) -> int:
    load_dotenv()
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
