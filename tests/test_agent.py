import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from agent import publisher  # noqa: E402
from agent.commissions import rate_for  # noqa: E402
from agent.config import Config  # noqa: E402
from agent.content import (  # noqa: E402
    DISCLOSURE,
    ensure_disclosure,
    parse_front_matter,
    qa_article,
    slugify,
)
from agent.keywords import classify, expand, merge_keywords, next_keyword  # noqa: E402
from agent.niches import rank_niches  # noqa: E402
from agent.products import affiliate_url, parse_asin  # noqa: E402
from agent.publisher import PublishError, deploy_to_github  # noqa: E402
from agent.site import inline_md, md_to_html  # noqa: E402


class TestProducts(unittest.TestCase):
    def test_parse_asin_from_url(self):
        self.assertEqual(parse_asin("https://www.amazon.com/Some-Thing/dp/B0REAL1234/ref=sr_1_3"), "B0REAL1234")
        self.assertEqual(parse_asin("https://www.amazon.com/gp/product/b0real1234?th=1"), "B0REAL1234")
        self.assertEqual(parse_asin("B0REAL1234"), "B0REAL1234")

    def test_parse_asin_invalid(self):
        with self.assertRaises(ValueError):
            parse_asin("not-an-asin")
        with self.assertRaises(ValueError):
            parse_asin("")

    def test_affiliate_url(self):
        url = affiliate_url("B0REAL1234", "mytag-20", "amazon.com")
        self.assertEqual(url, "https://www.amazon.com/dp/B0REAL1234?tag=mytag-20")
        url2 = affiliate_url("B0REAL1234", "mytag-20", "amazon.co.uk", subid="kitchen-article")
        self.assertIn("tag=mytag-20", url2)
        self.assertIn("ascsubtag=kitchen-article", url2)
        url3 = affiliate_url("B0REAL1234", "", "amazon.com")
        self.assertEqual(url3, "https://www.amazon.com/dp/B0REAL1234")


class TestNiches(unittest.TestCase):
    def test_commission_math(self):
        rows = rank_niches(
            [
                {"name": "Cheap books", "category": "physical_books", "avg_price_usd": 18,
                 "monthly_searches": 12000, "competition": 0.5, "buyer_intent": 3.5, "content_ease": 4},
                {"name": "Luxury", "category": "luxury_beauty", "avg_price_usd": 85,
                 "monthly_searches": 6000, "competition": 0.85, "buyer_intent": 4.5, "content_ease": 3},
            ]
        )
        by_name = {r["name"]: r for r in rows}
        self.assertAlmostEqual(by_name["Luxury"]["commission_per_sale"], 8.5)
        self.assertAlmostEqual(by_name["Cheap books"]["commission_per_sale"], 0.81)
        # 100 / 8.5 = 11.76 sales -> 11.8
        self.assertEqual(by_name["Luxury"]["sales_for_100_usd"], 11.8)
        self.assertGreaterEqual(rows[0]["score"], rows[1]["score"])

    def test_unknown_category(self):
        with self.assertRaises(KeyError):
            rate_for("does_not_exist")


class TestMarkdown(unittest.TestCase):
    def test_inline(self):
        html = inline_md("**bold** and *em* and [link](https://www.amazon.com/dp/X?tag=a-20)")
        self.assertIn("<strong>bold</strong>", html)
        self.assertIn("<em>em</em>", html)
        self.assertIn('rel="nofollow sponsored noopener"', html)

    def test_escapes_html(self):
        html = inline_md("<script>alert(1)</script>")
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_blocks(self):
        md = """## Heading

> quote

| A | B |
|---|---|
| 1 | [x](https://example.com) |

- one
- **two**

1. first
2. second

<!-- hidden -->
"""
        html = md_to_html(md)
        self.assertIn("<h2>Heading</h2>", html)
        self.assertIn("<blockquote>", html)
        self.assertIn("<th>A</th>", html)
        self.assertIn("<td><a href=\"https://example.com\"", html)
        self.assertIn("<ul><li>one</li>", html)
        self.assertIn("<ol><li>first</li>", html)
        self.assertNotIn("hidden", html)


class TestContentHelpers(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Best Chef Knife for Home Cooks!"), "best-chef-knife-for-home-cooks")
        self.assertEqual(slugify("  "), "article")

    def test_ensure_disclosure_inserts_after_h1(self):
        out = ensure_disclosure("# Title\n\nBody text.")
        self.assertTrue(out.startswith(f"# Title\n\n> {DISCLOSURE}"))
        self.assertEqual(ensure_disclosure(out), out)

    def test_front_matter_roundtrip(self):
        text = "---\ntitle: Hello: World\ndescription: A thing\n---\n\n# Hello\n\nBody"
        meta, body = parse_front_matter(text)
        self.assertEqual(meta["title"], "Hello: World")
        self.assertEqual(body, "# Hello\n\nBody")


class _FakeLLM(BaseHTTPRequestHandler):
    def do_POST(self):  # noqa: N802
        length = int(self.headers.get("Content-Length", 0))
        _ = json.loads(self.rfile.read(length))
        content = "# Best Test Knife for Beginners\n\nA short honest intro.\n\n## Quick picks\n\n- A\n"
        payload = json.dumps({"choices": [{"message": {"content": content}}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *args):
        pass


class TestKeywordsAndQA(unittest.TestCase):
    def test_classify(self):
        intent, score = classify("best chef knife under $50")
        self.assertEqual(intent, "commercial")
        self.assertGreater(score, 1.2)
        info_intent, info_score = classify("how to sharpen a knife")
        self.assertEqual(info_intent, "informational")
        self.assertLess(info_score, 0.5)

    def test_offline_expand_merge_pick(self):
        items, notes = expand("chef knife", online=False)
        self.assertGreaterEqual(len(items), 5)
        self.assertTrue(any("offline" in n for n in notes))
        merged = merge_keywords([], items, category="kitchen", niche_name="Kitchen knives")
        self.assertTrue(all(e["category"] == "kitchen" for e in merged))
        for e in merged:
            e["covered"] = False
        pick = next_keyword(merged, {"kitchen"})
        self.assertIsNotNone(pick)
        pick = next_keyword(merged, {"automotive"})
        self.assertIsNotNone(pick)  # falls back to any uncovered keyword

    def _wordy_body(self, link: str) -> str:
        sentence = "This guide explains how to choose a kitchen knife that fits your hand and your cooking style. "
        return (
            f"# Best Test Knife\n\n> {DISCLOSURE}\n\n"
            f"See the [Test Knife]({link}) for details.\n\n## How we picked\n\n"
            + sentence * 40
        )

    def test_qa_good_article(self):
        cfg = Config(tracking_id="tag-20")
        body = self._wordy_body("https://www.amazon.com/dp/B0REAL1234?tag=tag-20")
        qa = qa_article({"title": "Best Test Knife"}, body, cfg)
        self.assertTrue(qa["ok"], qa)
        self.assertEqual(qa["links"], 1)

    def test_qa_errors(self):
        cfg = Config(tracking_id="tag-20")
        no_tag = self._wordy_body("https://www.amazon.com/dp/B0REAL1234")
        qa = qa_article({"title": "Best Test Knife"}, no_tag, cfg)
        self.assertFalse(qa["ok"])
        self.assertTrue(any("tracking ID" in e for e in qa["errors"]))

        skeleton = "# Title\n\n> " + DISCLOSURE + "\n\n<!-- DRAFT SKELETON -->\n\nShort."
        qa2 = qa_article({"title": "Title"}, skeleton, cfg)
        self.assertFalse(qa2["ok"])

        no_disclosure = self._wordy_body("https://www.amazon.com/dp/B0REAL1234?tag=tag-20").replace(DISCLOSURE, "")
        qa3 = qa_article({"title": "Title"}, no_disclosure, cfg)
        self.assertFalse(qa3["ok"])


class _FakeGitHub(BaseHTTPRequestHandler):
    state = {"blobs": 0, "deployed": False, "pages": False, "refs": [], "patches": 0}

    def _send(self, code, obj=None):
        payload = json.dumps(obj).encode() if obj is not None else b""
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def _read(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length) or b"{}")

    def do_GET(self):  # noqa: N802
        p = urlparse(self.path).path
        st = self.state
        if p == "/repos/me/site":
            self._send(200, {"default_branch": "main"})
        elif p == "/repos/me/site/git/ref/heads/main":
            self._send(200, {"object": {"sha": "c0"}}) if st["deployed"] else self._send(404, {"message": "Not Found"})
        elif p == "/repos/me/site/git/commits/c0":
            self._send(200, {"tree": {"sha": "t0"}})
        elif p == "/repos/me/site/pages":
            self._send(200, {}) if st["pages"] else self._send(404, {"message": "Not Found"})
        else:
            self._send(404, {"message": "Not Found"})

    def do_POST(self):  # noqa: N802
        p = urlparse(self.path).path
        self._read()
        st = self.state
        if p.endswith("/git/blobs"):
            st["blobs"] += 1
            self._send(201, {"sha": f"b{st['blobs']}"})
        elif p.endswith("/git/trees"):
            self._send(201, {"sha": "t1"})
        elif p.endswith("/git/commits"):
            self._send(201, {"sha": "c1"})
        elif p.endswith("/git/refs"):
            st["refs"].append("refs/heads/main")
            st["deployed"] = True
            self._send(201, {})
        elif p.endswith("/pages"):
            st["pages"] = True
            self._send(201, {})
        else:
            self._send(404, {"message": "Not Found"})

    def do_PATCH(self):  # noqa: N802
        self._read()
        self.state["patches"] += 1
        self._send(200, {"object": {"sha": "c1"}})

    def log_message(self, *args):
        pass


class TestPublisher(unittest.TestCase):
    def test_deploy_to_github_flow(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), _FakeGitHub)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        old_api = publisher.API
        publisher.API = f"http://127.0.0.1:{port}"
        tmp = tempfile.TemporaryDirectory()
        dist = Path(tmp.name)
        (dist / "index.html").write_text("<h1>hi</h1>", encoding="utf-8")
        (dist / "style.css").write_text("body{}", encoding="utf-8")
        try:
            _FakeGitHub.state = {"blobs": 0, "deployed": False, "pages": False, "refs": [], "patches": 0}
            res1 = deploy_to_github(dist, "me/site", "main", "fake-token")
            self.assertEqual(res1["files"], 2)
            self.assertEqual(res1["url"], "https://me.github.io/site/")
            self.assertIn("enabled", res1["pages"])
            self.assertEqual(_FakeGitHub.state["refs"], ["refs/heads/main"])

            res2 = deploy_to_github(dist, "me/site", "main", "fake-token")
            self.assertEqual(res2["pages"], "already enabled")
            self.assertEqual(_FakeGitHub.state["patches"], 1)

            with self.assertRaises(PublishError):
                deploy_to_github(dist, "bad-repo-name", "main", "fake-token")
        finally:
            publisher.API = old_api
            server.shutdown()
            server.server_close()
            tmp.cleanup()


class _FakeWriterLLM(BaseHTTPRequestHandler):
    def do_POST(self):  # noqa: N802
        length = int(self.headers.get("Content-Length", 0))
        self.rfile.read(length)
        sentence = "This guide explains how to choose a kitchen knife that fits your hand and your cooking style. "
        content = (
            "# Best Test Knife for Home Cooks\n\n"
            f"> {DISCLOSURE}\n\n"
            "A short honest intro. See the [Test Chef Knife](https://www.amazon.com/dp/B0REAL1234?tag=mytag-20).\n\n"
            "## How we picked\n\n" + sentence * 45
        )
        payload = json.dumps({"choices": [{"message": {"content": content}}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *args):
        pass


class TestEndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self.tmp.name)
        self.env = {**os.environ, "AMAZON_AGENT_HOME": str(self.ws)}

    def tearDown(self):
        self.tmp.cleanup()

    def cli(self, *args, check=True):
        proc = subprocess.run(
            [sys.executable, "-m", "agent", *args],
            cwd=REPO,
            env=self.env,
            capture_output=True,
            text=True,
        )
        if check and proc.returncode != 0:
            self.fail(f"command failed: {args}\nstdout: {proc.stdout}\nstderr: {proc.stderr}")
        return proc

    def test_full_offline_pipeline(self):
        self.cli("init", "--tag", "mytag-20", "--site-url", "https://picks.example", "--site-name", "Picks")
        self.cli("eligibility", "--confirm")
        self.cli(
            "products", "add", "https://www.amazon.com/dp/B0REAL1234",
            "--title", "Test Chef Knife", "--niche", "kitchen", "--price", "45",
        )
        self.cli("products", "add", "B0PLACE001", "--title", "Fake", "--niche", "kitchen", "--placeholder")
        self.cli("content", "brief", "best chef knife", "--niche", "kitchen")
        out = self.cli("content", "draft", "best chef knife", "--niche", "kitchen")
        self.assertIn("skeleton", out.stdout)

        article = (self.ws / "articles" / "best-chef-knife.md").read_text(encoding="utf-8")
        self.assertIn(DISCLOSURE, article)
        self.assertIn("https://www.amazon.com/dp/B0REAL1234?tag=mytag-20", article)
        self.assertNotIn("dp/B0PLACE001", article)

        self.cli("site", "build")
        dist = self.ws / "dist"
        for name in ("index.html", "best-chef-knife.html", "about.html", "privacy.html",
                     "sitemap.xml", "robots.txt", "style.css"):
            self.assertTrue((dist / name).exists(), name)
        page = (dist / "best-chef-knife.html").read_text(encoding="utf-8")
        self.assertIn("tag=mytag-20", page)
        self.assertIn("rel=\"nofollow sponsored noopener\"", page)
        self.assertIn("<loc>https://picks.example/best-chef-knife.html</loc>", (dist / "sitemap.xml").read_text())

        self.cli("kpi", "add", "--clicks", "40", "--orders", "2", "--commission", "4.10")
        report = self.cli("kpi", "report").stdout
        self.assertIn("$4.10", report)
        self.assertIn("5.00%", report)
        self.assertIn("$0.1025", report)

        status = self.cli("status").stdout
        self.assertIn("1 real", status)
        self.assertIn("articles:      1", status)

    def test_run_creates_defaults(self):
        out = self.cli("run", "--niche", "kitchen")
        self.assertIn("Kitchen knives", out.stdout)
        self.assertTrue((self.ws / "config.json").exists())
        self.assertTrue(len(list((self.ws / "articles").glob("*.md"))) == 1)
        self.assertTrue((self.ws / "dist" / "index.html").exists())

    def test_auto_with_llm_runs_qa(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), _FakeWriterLLM)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            cfg = Config(
                tracking_id="mytag-20",
                site_url="https://picks.example",
                niche="kitchen",
                seed_keywords="chef knife",
                llm_base_url=f"http://127.0.0.1:{port}/v1",
                llm_model="mock",
            )
            cfg.save(self.ws)
            self.cli("products", "add", "B0REAL1234", "--title", "Test Chef Knife", "--niche", "kitchen", "--price", "45")
            out = self.cli("auto", "--offline", "--llm", "--max", "1", "--publish")
            self.assertIn("QA: PASS", out.stdout)
            self.assertIn("Publish skipped", out.stdout)
            self.assertTrue((self.ws / "runs.jsonl").exists())
            self.assertTrue((self.ws / "keywords.json").exists())
            self.assertTrue((self.ws / "dist" / "index.html").exists())
            articles = list((self.ws / "articles").glob("*.md"))
            self.assertEqual(len(articles), 1)
            self.assertIn("tag=mytag-20", articles[0].read_text(encoding="utf-8"))
            # QA command agrees
            qa_out = self.cli("content", "qa")
            self.assertIn("[OK  ]", qa_out.stdout)
        finally:
            server.shutdown()
            server.server_close()

    def test_llm_draft_path_with_local_mock(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), _FakeLLM)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            cfg = Config(
                tracking_id="mytag-20",
                llm_base_url=f"http://127.0.0.1:{port}/v1",
                llm_model="mock-model",
            )
            cfg.save(self.ws)
            products = [{"asin": "B0REAL1234", "title": "Test Knife", "niche": "kitchen",
                         "price_usd": 45, "notes": "full tang", "placeholder": False}]
            from agent.content import draft_article

            path, used_llm = draft_article(
                self.ws, cfg, "best test knife", "kitchen", slug="best-test-knife",
                use_llm=True, products=products,
            )
            self.assertTrue(used_llm)
            text = path.read_text(encoding="utf-8")
            self.assertIn("title: Best Test Knife for Beginners", text)
            self.assertIn(DISCLOSURE, text)  # inserted because mock response omitted it
            self.assertIn("A short honest intro.", text)
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
