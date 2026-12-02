"""The site build: the landing page, both sections side by side, and the skill text the AI skills
page copies, which can never carry anyone's own job-search data. Also that each skill's text holds
everything it names, with no program to run or download."""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parents[2]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


site_build = load("site_build", REPO / "build.py")
jobs_build = site_build.jobs


class SiteBuild(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.out = cls.tmp / "site"
        site_build.build(cls.out, runtimes=False)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def test_layout(self):
        for rel in ("index.html", ".nojekyll", "practice/index.html", "practice/data.json", "jobs/index.html",
                    "jobs/jobs.js", "jobs/tracker-worker.js", "jobs/skills.json",
                    "jobs/py/job_tracker.py", "jobs/py/gmail_message.py", "jobs/py/postings.py", "jobs/py/tracker_api.py",
                    "jobs/shortlist.js", "jobs/shortlist-data.js", "jobs/sample-postings.json",
                    "jobs/mail-import.js", "jobs/apps-script/Code.gs", "jobs/apps-script/Search.gs",
                    "jobs/apps-script/appsscript.json"):
            self.assertTrue((self.out / rel).is_file(), rel)

    def test_every_page_loads_analytics_and_links_the_privacy_page(self):
        self.assertTrue((self.out / "practice" / "analytics.js").is_file())
        for page, up, src in (("index.html", "", "practice/analytics.js"),
                              ("privacy.html", "", "practice/analytics.js"),
                              ("practice/index.html", "../", "analytics.js"),
                              ("jobs/index.html", "../", "../practice/analytics.js")):
            html = (self.out / page).read_text(encoding="utf-8")
            self.assertIn(f'<script type="module" src="{src}"></script>', html, page)
            self.assertIn(f'href="{up}privacy.html"', html, page)

    def test_analytics_is_cloudflares_alone(self):
        """The privacy page describes Cloudflare Web Analytics: no other analytics may be loaded."""
        self.assertIn("static.cloudflareinsights.com", (self.out / "practice" / "analytics.js").read_text(encoding="utf-8"))
        for page in ("index.html", "privacy.html", "practice/index.html", "jobs/index.html", "practice/analytics.js"):
            self.assertNotRegex((self.out / page).read_text(encoding="utf-8"), r"googletagmanager|gtag|_ga\b", page)

    def test_landing_page_sends_old_links_to_practice(self):
        html = (self.out / "index.html").read_text(encoding="utf-8")
        self.assertIn('location.replace(`practice/${location.hash}`)', html)
        self.assertIn('addEventListener("hashchange", toPractice)', html)
        self.assertIn('href="practice/"', html)
        self.assertIn('href="jobs/"', html)

    def test_urls_are_relative(self):
        """GitHub Pages serves the site under /<repo>/, so nothing may point at the domain's root."""
        for page in ("index.html", "privacy.html", "jobs/index.html"):
            html = (self.out / page).read_text(encoding="utf-8")
            self.assertEqual(re.findall(r'(?:href|src)="/[^/]', html), [], page)
        worker = (self.out / "jobs" / "tracker-worker.js").read_text(encoding="utf-8")
        self.assertIn('"../practice/vendor/pyodide/pyodide.mjs"', worker)
        self.assertIn('href="../practice/styles.css"', (self.out / "jobs" / "index.html").read_text(encoding="utf-8"))

    def test_the_jobs_page_runs_the_tracker_it_was_built_with(self):
        for name in jobs_build.TRACKER_FILES:
            self.assertEqual((self.out / "jobs" / "py" / name).read_bytes(), (jobs_build.TRACKER / name).read_bytes())

    def test_the_shortlist_sample_is_the_kits_example(self):
        self.assertEqual((self.out / "jobs" / "sample-postings.json").read_bytes(), jobs_build.SAMPLE_POSTINGS.read_bytes())

    def test_nothing_is_offered_for_download(self):
        jobs = self.out / "jobs"
        self.assertEqual([p.name for p in jobs.rglob("*") if p.suffix in (".zip", ".md")], [])


class SkillText(unittest.TestCase):
    """What each Copy skill button copies: it has to work with nothing else from this repo."""

    @classmethod
    def setUpClass(cls):
        cls.texts = {skill: jobs_build.skill_text(skill) for skill in jobs_build.SKILLS}

    def test_every_skill_in_the_kit_can_be_copied(self):
        """On a card of its own, or as part of another skill's text."""
        folders = {p.name for p in (jobs_build.KIT / "skills").iterdir() if p.is_dir()}
        carried = {rel.split("/")[1] for files in jobs_build.SKILLS.values() for rel in files.values()
                   if rel.endswith("/SKILL.md")}
        self.assertEqual(folders, set(jobs_build.SKILLS) | carried)

    def test_a_skill_carries_every_document_in_its_folder(self):
        for skill, files in jobs_build.SKILLS.items():
            folder = jobs_build.KIT / "skills" / skill
            docs = {p.relative_to(jobs_build.KIT).as_posix() for p in folder.rglob("*.md") if p.name != "SKILL.md"}
            self.assertLessEqual(docs, set(files.values()), skill)

    def test_the_text_is_the_files_without_their_settings_block(self):
        for skill, text in self.texts.items():
            self.assertTrue(text.startswith("# "), skill)
            self.assertNotIn("\ndescription: ", text, skill)
            for name in jobs_build.SKILLS[skill]:
                self.assertIn(f"\n===== {name} =====\n", text, skill)

    def test_every_file_a_skill_names_is_in_its_text(self):
        for skill, text in self.texts.items():
            named = set(re.findall(r"(?:references|examples)/[\w./-]*\.\w+|[\w-]+(?:briefs|outline)\.md", text))
            self.assertLessEqual(named, set(jobs_build.SKILLS[skill]), skill)

    def test_filling_applications_looks_for_no_contacts(self):
        """Finding people is the job-contacts skill alone."""
        for handover in ("`job-contacts`", "contacts.md", "# Job contacts", "People to contact"):
            self.assertNotIn(handover, self.texts["job-apply"])

    def test_no_skill_needs_a_program(self):
        """An agent gets the text alone: nothing may send it to a script, or to fetch one."""
        program = re.compile(r"scripts/|\w\.py\b|\bpython\b|pip install|\.zip\b", re.IGNORECASE)
        for skill, text in self.texts.items():
            self.assertIsNone(program.search(text), skill)

    def test_only_the_named_files_reach_the_site(self):
        """Someone's own data in the kit folder (it's where the skills keep it) stays out."""
        with tempfile.TemporaryDirectory() as d:
            kit = Path(d) / "job-search"
            shutil.copytree(jobs_build.KIT, kit, ignore=shutil.ignore_patterns("__pycache__"))
            for rel in ("reference/profile.yaml", "reference/resume.md", "applications/x/job.md", "tracker.csv",
                        "job-paths.json", "guides/northwind-interview-guide.md", "skills/job-apply/notes.md",
                        "resumes/2026-11-30/review.md"):
                (kit / rel).parent.mkdir(parents=True, exist_ok=True)
                (kit / rel).write_text("PRIVATE-DATA", encoding="utf-8")
            with mock.patch.object(jobs_build, "KIT", kit):
                jobs_build.write_skills(Path(d) / "skills.json")
            self.assertNotIn("PRIVATE-DATA", (Path(d) / "skills.json").read_text(encoding="utf-8"))


class Skills(unittest.TestCase):
    def skill_text(self, *parts: str) -> str:
        return (jobs_build.KIT / "skills").joinpath(*parts).read_text(encoding="utf-8")

    def test_the_profile_questions_cover_every_field_in_the_schema(self):
        """A missing profile is written from these questions, so a field they skip is never asked."""
        asked = set(re.findall(r"`([a-z_./]+)`", self.skill_text("application-profile", "SKILL.md")))
        asked |= {name.split(".")[-1] for name in asked}
        schema = json.loads((jobs_build.KIT / "profile.schema.json").read_text(encoding="utf-8"))
        for section, spec in schema["properties"].items():
            for key, field in spec.get("properties", {section: spec}).items():
                self.assertIn(key, asked, f"{section}.{key}")
                for value in field.get("enum", []):
                    if value:
                        self.assertIn(value, asked, f"{section}.{key}: {value}")

    def test_the_tracker_header_is_the_sample_trackers(self):
        """job-apply writes tracker.csv by hand, so the header it is told must be the real one."""
        header = (jobs_build.KIT / "examples" / "tracker.csv").read_text(encoding="utf-8-sig").splitlines()[0]
        self.assertIn(f"\n{header}\n", self.skill_text("job-apply", "SKILL.md"))

    def test_the_search_job_find_saves_is_one_the_page_reads(self):
        sys.path.insert(0, str(jobs_build.TRACKER))
        import postings

        block = re.search(r"```json\n(.*?)```", self.skill_text("job-find", "SKILL.md"), re.DOTALL).group(1)
        data = postings.empty()
        counts = postings.add_searches(data, json.loads(block))
        self.assertEqual((counts["new"], counts["skipped"]), (1, 0))
        self.assertEqual(data["postings"][0]["salary_min"], 150000)
        self.assertEqual(data["postings"][0]["fit"], "strong")

    def test_the_profile_step_opens_job_apply_and_closes_the_career_record(self):
        apply = self.skill_text("job-apply", "SKILL.md")
        self.assertLess(apply.index("follow the `application-profile` skill"), apply.index("## For each job link"))
        steps = self.skill_text("career-record", "SKILL.md").split("## Steps")[1].split("## Documents")[0]
        self.assertIn("follow the `application-profile` skill", steps.strip().splitlines()[-1])

    def test_career_record_stands_alone(self):
        """It is used on a work computer by itself, so all it can lean on is the profile step it ends with."""
        self.assertEqual([p.name for p in (jobs_build.KIT / "skills" / "career-record").iterdir()], ["SKILL.md"])
        text = self.skill_text("career-record", "SKILL.md") + self.skill_text("application-profile", "SKILL.md")
        for other in ("scripts/", "references/"):
            self.assertNotIn(other, text)
        self.assertNotIn("job-apply", self.skill_text("career-record", "SKILL.md"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
