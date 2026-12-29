from __future__ import annotations

import html
import re
from datetime import date
from pathlib import Path

from .config import Config, ensure_workspace, workspace_dir
from .content import DISCLOSURE, list_articles

# ---------------------------------------------------------------------------
# Minimal Markdown -> HTML (headings, paragraphs, lists, tables, links, code)
# ---------------------------------------------------------------------------

_LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:https?://|/)[^\s)]+)\)")
_BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
_ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)")
_CODE_RE = re.compile(r"`([^`]+)`")


def inline_md(text: str) -> str:
    """Inline markdown. Escapes HTML first; links get rel=nofollow sponsored."""
    text = html.escape(text, quote=False)
    code_tokens: list[str] = []

    def stash_code(m):
        code_tokens.append(m.group(0))
        return f"\x00{len(code_tokens) - 1}\x00"

    text = _CODE_RE.sub(stash_code, text)

    def link_repl(m):
        label, url = m.group(1), m.group(2)
        return f'<a href="{url}" rel="nofollow sponsored noopener" target="_blank">{label}</a>'

    text = _LINK_RE.sub(link_repl, text)
    text = _BOLD_RE.sub(r"<strong>\1</strong>", text)
    text = _ITALIC_RE.sub(r"<em>\1</em>", text)
    for i, token in enumerate(code_tokens):
        text = text.replace(f"\x00{i}\x00", f"<code>{token}</code>")
    return text


def _split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [cell.strip() for cell in line.split("|")]


def _is_table_separator(line: str) -> bool:
    cells = _split_row(line)
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells)


def _is_table_start(lines: list[str], i: int) -> bool:
    return "|" in lines[i] and i + 1 < len(lines) and _is_table_separator(lines[i + 1])


def md_to_html(md: str) -> str:
    lines = md.splitlines()
    out: list[str] = []
    para: list[str] = []
    i, n = 0, len(lines)

    def flush_para():
        if para:
            out.append("<p>" + inline_md(" ".join(para)) + "</p>")
            para.clear()

    while i < n:
        raw = lines[i]
        stripped = raw.strip()

        if stripped.startswith("```"):
            flush_para()
            i += 1
            code = []
            while i < n and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>")
        elif not stripped:
            flush_para()
            i += 1
        elif stripped.startswith("<!--"):
            flush_para()
            while i < n and "-->" not in lines[i]:
                i += 1
            i += 1
        elif stripped.startswith("#"):
            flush_para()
            level = len(stripped) - len(stripped.lstrip("#"))
            level = min(max(level, 1), 6)
            out.append(f"<h{level}>{inline_md(stripped[level:].strip())}</h{level}>")
            i += 1
        elif stripped == "---":
            flush_para()
            out.append("<hr>")
            i += 1
        elif stripped.startswith(">"):
            flush_para()
            quote = []
            while i < n and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip())
                i += 1
            out.append("<blockquote><p>" + inline_md(" ".join(quote)) + "</p></blockquote>")
        elif _is_table_start(lines, i):
            flush_para()
            header = _split_row(lines[i])
            i += 2
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(_split_row(lines[i]))
                i += 1
            thead = "".join(f"<th>{inline_md(c)}</th>" for c in header)
            tbody = "".join(
                "<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in row) + "</tr>" for row in rows
            )
            out.append(f"<div class=\"table-wrap\"><table><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table></div>")
        elif re.match(r"^[-*+]\s+", stripped) or re.match(r"^\d+\.\s+", stripped):
            flush_para()
            ordered = bool(re.match(r"^\d+\.\s+", stripped))
            pattern = r"^\d+\.\s+" if ordered else r"^[-*+]\s+"
            items = []
            while i < n and re.match(pattern, lines[i].strip()):
                items.append(re.sub(pattern, "", lines[i].strip()))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline_md(item)}</li>" for item in items) + f"</{tag}>")
        else:
            para.append(stripped)
            i += 1

    flush_para()
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Templates
# ---------------------------------------------------------------------------

STYLE_CSS = """:root { --ink: #1c1917; --muted: #57534e; --paper: #faf8f5; --card: #ffffff; --line: #e7e5e4; --accent: #0f766e; }
* { box-sizing: border-box; }
html { font-size: 17px; }
body { margin: 0; background: var(--paper); color: var(--ink); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height: 1.65; }
.site-header, main, footer { max-width: 760px; margin: 0 auto; padding: 0 20px; }
.site-header { display: flex; justify-content: space-between; align-items: center; gap: 16px; padding-top: 24px; padding-bottom: 24px; }
.brand { font-weight: 700; font-size: 1.15rem; letter-spacing: -0.01em; color: var(--ink); text-decoration: none; }
nav a { color: var(--muted); text-decoration: none; margin-left: 16px; font-size: 0.95rem; }
nav a:hover { color: var(--accent); }
h1 { font-size: 2rem; line-height: 1.2; letter-spacing: -0.02em; margin: 0.4em 0 0.5em; }
h2 { font-size: 1.4rem; line-height: 1.3; margin-top: 2em; }
h3 { font-size: 1.12rem; margin-top: 1.6em; }
p { margin: 0.9em 0; }
a { color: var(--accent); text-underline-offset: 2px; }
blockquote { margin: 1.2em 0; padding: 10px 16px; background: #f0fdfa; border-left: 3px solid var(--accent); color: #134e4a; font-size: 0.9rem; border-radius: 0 6px 6px 0; }
blockquote p { margin: 0; }
.table-wrap { overflow-x: auto; margin: 1.2em 0; }
table { width: 100%; border-collapse: collapse; background: var(--card); font-size: 0.92rem; }
th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--line); vertical-align: top; }
th { background: #f5f5f4; font-weight: 600; white-space: nowrap; }
hr { border: 0; border-top: 1px solid var(--line); margin: 2em 0; }
code { background: #f5f5f4; padding: 1px 5px; border-radius: 4px; font-size: 0.9em; }
pre { background: #1c1917; color: #fafaf9; padding: 14px 16px; border-radius: 8px; overflow-x: auto; }
pre code { background: transparent; padding: 0; color: inherit; }
ul, ol { padding-left: 1.3em; }
li { margin: 0.35em 0; }
.meta { color: var(--muted); font-size: 0.88rem; margin-top: -0.3em; }
.hero { padding: 32px 0 8px; }
.hero p { color: var(--muted); font-size: 1.05rem; max-width: 60ch; }
.cards { list-style: none; padding: 0; display: grid; gap: 14px; margin: 24px 0 48px; }
.cards li { background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 18px 20px; margin: 0; }
.cards a { font-weight: 650; font-size: 1.08rem; text-decoration: none; }
.cards a:hover { text-decoration: underline; }
.cards p { margin: 6px 0 0; color: var(--muted); font-size: 0.93rem; }
.empty { background: var(--card); border: 1px dashed var(--line); border-radius: 10px; padding: 20px; color: var(--muted); }
footer { border-top: 1px solid var(--line); margin-top: 56px; padding-top: 20px; padding-bottom: 40px; color: var(--muted); font-size: 0.85rem; }
footer p { margin: 0.4em 0; }
@media (prefers-color-scheme: dark) {
  :root { --ink: #f5f5f4; --muted: #a8a29e; --paper: #1c1917; --card: #292524; --line: #44403c; --accent: #5eead4; }
  blockquote { background: #134e4a33; color: #99f6e4; }
  th { background: #292524; }
  code { background: #292524; }
}
"""


def _page(title: str, description: str, body_html: str, cfg: Config) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description[:160])}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-header">
  <a class="brand" href="index.html">{html.escape(cfg.site_name)}</a>
  <nav><a href="about.html">About</a><a href="privacy.html">Privacy</a></nav>
</header>
<main>
{body_html}
</main>
<footer>
  <p>{html.escape(DISCLOSURE)}</p>
  <p>&copy; {html.escape(cfg.site_name)}. Independent guides; product details and prices can change — always confirm on the retailer's page.</p>
</footer>
</body>
</html>
"""


def _article_html(meta: dict, body: str, cfg: Config) -> str:
    body = body.strip()
    if body.startswith("# "):
        body = "\n".join(body.splitlines()[1:]).lstrip("\n")
    content = md_to_html(body)
    updated = meta.get("updated", "")
    meta_line = f'<p class="meta">Updated {html.escape(updated)}</p>' if updated else ""
    heading = f"<h1>{html.escape(meta.get('title', 'Article'))}</h1>"
    return _page(
        f"{meta.get('title', 'Article')} — {cfg.site_name}",
        meta.get("description", ""),
        f"{heading}\n{meta_line}\n<article>\n{content}\n</article>",
        cfg,
    )


def _index_html(articles: list[dict], cfg: Config) -> str:
    if articles:
        cards = "\n".join(
            "<li><a href=\"{slug}.html\">{title}</a><p>{desc}</p></li>".format(
                slug=html.escape(a["meta"].get("slug", a["path"].stem)),
                title=html.escape(a["meta"].get("title", "Untitled")),
                desc=html.escape(a["meta"].get("description", "")),
            )
            for a in articles
        )
        listing = f'<ul class="cards">\n{cards}\n</ul>'
    else:
        listing = (
            '<div class="empty">No articles yet. Generate one with '
            "<code>python -m agent content draft \"best chef knife\" --niche kitchen</code> "
            "and rebuild the site.</div>"
        )
    body = (
        f'<section class="hero"><h1>{html.escape(cfg.site_name)}</h1>'
        f"<p>{html.escape(cfg.tagline)}</p></section>\n{listing}"
    )
    return _page(f"{cfg.site_name} — {cfg.tagline}", cfg.tagline, body, cfg)


def _about_html(cfg: Config) -> str:
    body = f"""<h1>About {html.escape(cfg.site_name)}</h1>
<p>{html.escape(cfg.site_name)} is an independent publisher of research-based buying guides. We compare products by their published specifications, materials, and the things that actually matter for everyday use, and we explain who each option is and is not for.</p>
<h2>How we make money</h2>
<p>Some links on this site are affiliate links. If you buy through them, we may earn a commission at no extra cost to you. This never changes the price you pay and does not determine which products we include.</p>
<h2>Corrections</h2>
<p>Prices, availability, and specifications change. Always confirm details on the retailer's product page before buying. If you spot an error, please get in touch through the site address below.</p>
<p>{html.escape(cfg.site_origin)}</p>"""
    return _page(f"About — {cfg.site_name}", f"About {cfg.site_name}", body, cfg)


def _privacy_html(cfg: Config) -> str:
    body = f"""<h1>Privacy Policy</h1>
<p>This page explains how {html.escape(cfg.site_name)} handles information.</p>
<h2>What we collect</h2>
<p>This is a static website. We do not require accounts and we do not ask you to submit personal information. Standard web-server logs may record technical data such as your IP address, browser type, and the pages you visit, for security and aggregate statistics.</p>
<h2>Cookies and affiliate links</h2>
<p>Outbound links to Amazon may set cookies that let Amazon attribute a purchase to this site. {html.escape(DISCLOSURE)} We do not control those cookies; see Amazon's own privacy notice for details.</p>
<h2>Third parties</h2>
<p>If we add analytics or advertising tools in the future, this policy will be updated before they are enabled.</p>
<h2>Contact</h2>
<p>{html.escape(cfg.site_origin)}</p>
<p><em>Last updated: {html.escape(date.today().isoformat())}</em></p>"""
    return _page(f"Privacy Policy — {cfg.site_name}", f"Privacy policy for {cfg.site_name}", body, cfg)


def build_site(ws: Path | None = None, cfg: Config | None = None) -> list[Path]:
    ws = ensure_workspace(ws)
    cfg = cfg or Config.load(ws)
    dist = ws / "dist"
    dist.mkdir(parents=True, exist_ok=True)
    for old in dist.glob("*.html"):
        old.unlink()
    written: list[Path] = []

    def write(name: str, text: str) -> None:
        p = dist / name
        p.write_text(text, encoding="utf-8")
        written.append(p)

    articles = list_articles(ws)
    for article in articles:
        meta = dict(article["meta"])
        slug = meta.get("slug") or article["path"].stem
        write(f"{slug}.html", _article_html(meta, article["body"], cfg))

    write("index.html", _index_html(articles, cfg))
    write("about.html", _about_html(cfg))
    write("privacy.html", _privacy_html(cfg))
    write("style.css", STYLE_CSS)
    write(".nojekyll", "")

    origin = cfg.site_origin
    urls = [("", "1.0"), ("about.html", "0.3"), ("privacy.html", "0.2")]
    urls += [(f"{a['meta'].get('slug', a['path'].stem)}.html", "0.8") for a in articles]
    today = date.today().isoformat()
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, priority in urls:
        sitemap.append(f"  <url><loc>{origin}/{loc}</loc><lastmod>{today}</lastmod><priority>{priority}</priority></url>")
    sitemap.append("</urlset>")
    write("sitemap.xml", "\n".join(sitemap) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n")
    return written
