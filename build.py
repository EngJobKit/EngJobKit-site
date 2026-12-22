"""Build the whole site into site/: the landing page and its neighbors, the interview practice app
and the Jobs section.

    python build.py                        # writes site/
    python build.py --serve                # ...then serves it at http://127.0.0.1:8765/
    python build.py --serve --no-browser

    site/index.html     the landing page (home/index.html), with its pictures in images/
    site/privacy.html   the privacy page (home/privacy.html)
    site/404.html       what GitHub Pages shows for an address that isn't there (home/404.html)
    site/og.png         the picture in link previews (made from home/og.html)
    site/sitemap.xml    every page search engines should list; robots.txt points to it
    site/practice/      the practice app (practice/tools/build_static.py)
    site/jobs/          the job tracker and the AI skills (jobs/build.py)

Everything runs in the browser; GitHub Pages publishes site/ as it is.
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import shutil
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
HOME = ROOT / "home"
HOME_FILES = ("index.html", "privacy.html", "404.html", "home.css", "og.png")


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


practice = _load("build_static", ROOT / "practice" / "tools" / "build_static.py")
jobs = _load("jobs_build", ROOT / "jobs" / "build.py")


SITE_URL = urljoin(practice.SITE_URL, "../")


def landing_page() -> str:
    """home/index.html with its {{counts}} filled in."""
    counts = {
        "coding": len(practice.problems.list_problems()),
        "algorithms": len(practice.algorithms.list_problems()),
        "designs": len(practice.designs.list_questions()),
        "behavioral": len(practice.behavioral.list_questions()),
    }
    page = (HOME / "index.html").read_text(encoding="utf-8")
    return re.sub(r"\{\{(\w+)\}\}", lambda m: str(counts[m[1]]), page)


def sitemap(paths: list[str]) -> str:
    urls = "".join(f"  <url><loc>{urljoin(SITE_URL, path)}</loc></url>\n" for path in paths)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'
    )


def robots() -> str:
    """Everything may be crawled except the files that hold the hidden tests."""
    return f"User-agent: *\nDisallow: /practice/tests/\n\nSitemap: {SITE_URL}sitemap.xml\n"


def build(out: Path = SITE, runtimes: bool = True) -> None:
    """Write the site to `out`. runtimes=False leaves out the runtimes (tests use it)."""
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    pages = practice.build(out / "practice", runtimes=runtimes)
    jobs.build(out / "jobs")
    for name in HOME_FILES:
        shutil.copy(HOME / name, out / name)
    (out / "index.html").write_text(landing_page(), encoding="utf-8")
    shutil.copytree(HOME / "images", out / "images")
    listed = ["", "jobs/", "privacy.html", *(f"practice/{path}" for path in pages)]
    (out / "sitemap.xml").write_text(sitemap(listed), encoding="utf-8")
    (out / "robots.txt").write_text(robots(), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")  # serve files as they are


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, default=SITE)
    parser.add_argument("--serve", action="store_true", help="serve the site after building it")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true", help="with --serve: don't open it")
    args = parser.parse_args()
    build(args.out)
    print(f"OK: site written to {args.out}")
    if args.serve:
        practice.serve(args.out, args.port, not args.no_browser)


if __name__ == "__main__":
    main()
