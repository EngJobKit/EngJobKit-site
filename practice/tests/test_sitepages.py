"""The HTML page at every public address, and the root build's landing page, sitemap and
robots.txt."""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

from support import EnvCase

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import build_static  # noqa: E402

from engjobkit import urls  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent


class _Text(HTMLParser):
    """The text a reader without JavaScript sees."""

    def __init__(self, html: str) -> None:
        super().__init__()
        self.out: list[str] = []
        self.skip = 0
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.skip += tag in ("script", "style")

    def handle_endtag(self, tag):
        self.skip -= tag in ("script", "style")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)

    @property
    def text(self) -> str:
        return re.sub(r"\s+", " ", " ".join(self.out))


def _meta(html: str, name: str) -> str | None:
    found = re.search(rf'<meta (?:name|property)="{re.escape(name)}" content="([^"]*)">', html)
    return unescape(found[1]) if found else None


class PageTests(EnvCase):
    def setUp(self) -> None:
        super().setUp()
        self.out = self.tmp_path / "site"
        self.listed = build_static.build(self.out, runtimes=False, url="https://x.test/practice/")

    def page(self, address: str) -> str:
        return (self.out / address / "index.html").read_text(encoding="utf-8")

    def test_every_track_problem_and_study_page_has_an_address(self):
        for address in (
            "", "coding", "coding/counter", "coding/counter/hints", "coding/counter/solution",
            "algorithms", "algorithms/pair-sum", "algorithms/pair-sum/hints",
            "algorithms/pair-sum/solution", "algorithms/learn", "algorithms/learn/basics",
            "system-design", "system-design/pastebin", "behavioral", "behavioral/disagreement",
            "behavioral/guide", "tech", "tech/demo", "history", "plan",
        ):  # fmt: skip
            with self.subTest(address=address):
                self.assertTrue((self.out / address / "index.html").exists())

    def test_the_text_is_in_the_page_itself(self):
        statement = json.loads(
            (self.out / "data/algo/x01_pair_sum.json").read_text(encoding="utf-8")
        )["statement_html"]
        words = _Text(statement).text.strip()[:60]
        self.assertIn(words, _Text(self.page("algorithms/pair-sum")).text)
        self.assertIn("they were right", _Text(self.page("behavioral/disagreement")).text)
        self.assertIn("Cache hot pastes", _Text(self.page("system-design/pastebin/reference")).text)

    def test_each_page_has_its_own_title_description_and_address(self):
        titles, descriptions = {}, {}
        for address in self.listed:
            html = self.page(address)
            with self.subTest(address=address):
                title = re.search(r"<title>(.*?)</title>", html)[1]
                description = _meta(html, "description")
                self.assertTrue(title.endswith("Eng Job Kit"), title)
                self.assertTrue(30 <= len(description) <= 200, description)
                self.assertNotIn(title, titles, titles.get(title))
                self.assertNotIn(description, descriptions, descriptions.get(description))
                titles[title] = descriptions[description] = address
                here = f"https://x.test/practice/{address}"
                self.assertIn(f'<link rel="canonical" href="{here}">', html)
                self.assertEqual(_meta(html, "og:url"), here)
                self.assertEqual(_meta(html, "og:image"), "https://x.test/og.png")
                data = re.search(r'<script type="application/ld\+json">(.*?)</script>', html)[1]
                self.assertEqual(json.loads(data)["@context"], "https://schema.org")

    def test_pages_about_you_are_not_for_search_engines(self):
        for address in ("history/", "plan/"):
            self.assertNotIn(address, self.listed)
            self.assertEqual(_meta(self.page(address), "robots"), "noindex")

    def test_links_are_relative_addresses_not_routes(self):
        """The section can be served from anywhere, and works before the app loads."""
        html = self.page("algorithms/pair-sum")
        self.assertNotRegex(html, r'<a\b[^>]*href="#/')
        self.assertIn('src="../../app.js"', html)
        self.assertIn('href="../../algorithms/"', html)

    def test_a_solution_page_shows_every_language(self):
        solution = self.page("algorithms/pair-sum/solution")
        self.assertIn("class Solution", _Text(solution).text)

    def test_an_address_is_an_id_without_its_number(self):
        self.assertEqual(urls.public_path("#/algo/problem/x01_pair_sum"), "algorithms/pair-sum/")
        self.assertIsNone(urls.public_path("#/algo/session/3"))


class RootBuildTests(EnvCase):
    """The repo root's build.py."""

    def setUp(self) -> None:
        super().setUp()
        spec = importlib.util.spec_from_file_location("root_build", ROOT / "build.py")
        self.build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.build)
        self.out = self.tmp_path / "site"
        self.build.build(self.out, runtimes=False)

    def read(self, name: str) -> str:
        return (self.out / name).read_text(encoding="utf-8")

    def test_the_landing_page_counts_what_there_is(self):
        page = self.read("index.html")
        self.assertNotIn("{{", page)
        counts = re.findall(r'class="round-count">([^<]*)<', page)
        self.assertEqual(len(counts), 4)
        self.assertRegex(counts[0], r"^\d+ problems$")

    def test_the_sitemap_lists_real_pages(self):
        found = re.findall(r"<loc>https://engjobkit\.com/(.*?)</loc>", self.read("sitemap.xml"))
        self.assertEqual(found[:3], ["", "jobs/", "privacy.html"])
        self.assertIn("practice/algorithms/", found)
        self.assertEqual(len(found), len(set(found)))
        for address in found:
            target = self.out / address
            self.assertTrue(
                (target / "index.html" if target.is_dir() else target).is_file(), address
            )
        self.assertNotIn("practice/history/", found)

    def test_robots_keeps_crawlers_off_the_hidden_tests_only(self):
        robots = self.read("robots.txt")
        self.assertEqual(re.findall(r"Disallow: (.*)", robots), ["/practice/tests/"])
        self.assertIn("Sitemap: https://engjobkit.com/sitemap.xml", robots)

    def test_the_pages_beside_the_app_link_only_to_what_exists(self):
        real = re.compile(r"practice/(coding|algorithms|system-design|behavioral|history|plan)/$")
        for name in ("index.html", "privacy.html", "404.html"):
            for ref in re.findall(r'\b(?:href|src)="([^"]+)"', self.read(name)):
                if re.match(r"(https?|mailto|data):", ref) or ref.startswith("#"):
                    continue
                path = ref.split("#")[0].removeprefix("/")
                if "algorithms/two-sum" in path:  # the fixture has other problems
                    self.assertTrue(list((ROOT / "practice/algorithms").glob("a*_two_sum")))
                    continue
                with self.subTest(page=name, ref=ref):
                    target = self.out / path
                    self.assertTrue(real.match(path) or target.exists(), ref)

    def test_the_preview_image_is_the_size_the_pages_say(self):
        png = (self.out / "og.png").read_bytes()
        size = (int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24], "big"))
        self.assertEqual(size, (1200, 630))
