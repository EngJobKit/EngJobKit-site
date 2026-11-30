"""The site build: the landing page, both sections side by side, and a skills zip that can never
carry anyone's own job-search data. Also that the kit's skills agree with each other."""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
import sys
import tempfile
import unittest
import zipfile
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
                    "jobs/jobs.js", "jobs/tracker-worker.js", "jobs/job-search.zip",
                    "jobs/py/job_tracker.py", "jobs/py/gmail_message.py", "jobs/py/postings.py", "jobs/py/tracker_api.py",
                    "jobs/finder.js", "jobs/finder-data.js", "jobs/sample-postings.json", "jobs/career-record.md",
                    "jobs/mail-import.js", "jobs/apps-script/Code.gs", "jobs/apps-script/appsscript.json"):
            self.assertTrue((self.out / rel).is_file(), rel)

    def test_landing_page_sends_old_links_to_practice(self):
        html = (self.out / "index.html").read_text(encoding="utf-8")
        self.assertIn('location.replace(`practice/${location.hash}`)', html)
        self.assertIn('addEventListener("hashchange", toPractice)', html)
        self.assertIn('href="practice/"', html)
        self.assertIn('href="jobs/"', html)

    def test_urls_are_relative(self):
        """GitHub Pages serves the site under /<repo>/, so nothing may point at the domain's root."""
        for page in ("index.html", "jobs/index.html"):
            html = (self.out / page).read_text(encoding="utf-8")
            self.assertEqual(re.findall(r'(?:href|src)="/[^/]', html), [], page)
        worker = (self.out / "jobs" / "tracker-worker.js").read_text(encoding="utf-8")
        self.assertIn('"../practice/vendor/pyodide/pyodide.mjs"', worker)
        self.assertIn('href="../practice/styles.css"', (self.out / "jobs" / "index.html").read_text(encoding="utf-8"))

    def test_the_jobs_page_runs_the_tracker_it_was_built_with(self):
        for name in jobs_build.TRACKER_FILES:
            self.assertEqual((self.out / "jobs" / "py" / name).read_bytes(), (jobs_build.TRACKER / name).read_bytes())

    def test_the_job_finder_sample_is_the_kits_example(self):
        self.assertEqual((self.out / "jobs" / "sample-postings.json").read_bytes(), jobs_build.SAMPLE_POSTINGS.read_bytes())

    def test_zip_holds_the_kit_under_one_folder(self):
        names = zipfile.ZipFile(self.out / "jobs" / "job-search.zip").namelist()
        self.assertTrue(all(n.startswith("job-search/") for n in names))
        skills = {n.split("/")[2] for n in names if n.startswith("job-search/skills/")}
        self.assertEqual(skills, {"career-record", "job-find", "job-apply", "job-contacts", "interview-prep"})
        for skill in skills:
            self.assertIn(f"job-search/skills/{skill}/SKILL.md", names)
        for rel in ("README.md", "profile.schema.json", ".gitignore", "examples/reference/profile.yaml"):
            self.assertIn(f"job-search/{rel}", names)


class KitZip(unittest.TestCase):
    """Someone's own data in the kit folder (it's where the skills keep it) stays out of the zip."""

    def test_personal_files_are_left_out(self):
        with tempfile.TemporaryDirectory() as d:
            kit = Path(d) / "job-search"
            shutil.copytree(jobs_build.KIT, kit, ignore=shutil.ignore_patterns("__pycache__"))
            for rel in ("reference/profile.yaml", "reference/resume.pdf", "applications/x/job.md", "tracker.csv", "postings.json", "job-paths.json",
                        "guides/northwind-interview-guide.md", ".env", "skills/settings.local.json",
                        "skills/job-apply/scripts/__pycache__/tracker.cpython-312.pyc", "emails.json"):
                (kit / rel).parent.mkdir(parents=True, exist_ok=True)
                (kit / rel).write_text("private", encoding="utf-8")
            with mock.patch.object(jobs_build, "KIT", kit):
                jobs_build.write_kit(Path(d) / "kit.zip")
            names = zipfile.ZipFile(Path(d) / "kit.zip").namelist()
            leaked = [n for n in names if n.endswith(("profile.yaml", "resume.pdf", "job.md", "tracker.csv", ".md", ".env",
                                                         ".json", ".pyc"))
                      and not n.startswith(("job-search/examples/", "job-search/skills/"))
                      and n not in ("job-search/README.md", "job-search/profile.schema.json",
                                    "job-search/.vscode/settings.json")]
            self.assertEqual(leaked, [])
            self.assertNotIn("job-search/skills/settings.local.json", names)
            self.assertFalse(any("__pycache__" in n for n in names))


class Skills(unittest.TestCase):
    def skill_text(self, *parts: str) -> str:
        return (jobs_build.KIT / "skills").joinpath(*parts).read_text(encoding="utf-8")

    def test_the_profile_questions_cover_every_field_in_the_schema(self):
        """job-apply writes a missing profile from these questions, so a field they skip is never asked."""
        asked = set(re.findall(r"`([a-z_./]+)`", self.skill_text("job-apply", "references", "profile-questions.md")))
        asked |= {name.split(".")[-1] for name in asked}
        schema = json.loads((jobs_build.KIT / "profile.schema.json").read_text(encoding="utf-8"))
        for section, spec in schema["properties"].items():
            for key, field in spec.get("properties", {section: spec}).items():
                self.assertIn(key, asked, f"{section}.{key}")
                for value in field.get("enum", []):
                    if value:
                        self.assertIn(value, asked, f"{section}.{key}: {value}")

    def test_files_the_skills_point_to_exist(self):
        skills = jobs_build.KIT / "skills"
        for skill in (p for p in skills.iterdir() if p.is_dir()):
            for doc in skill.rglob("*.md"):
                for rel in re.findall(r"(?:references|scripts)/[\w.-]+\.(?:md|py)", doc.read_text(encoding="utf-8")):
                    # "skills/<name>/..." names another skill's file; otherwise it's this skill's own
                    self.assertTrue((skill / rel).is_file() or any((s / rel).is_file() for s in skills.iterdir()),
                                    f"{doc.relative_to(skills)}: {rel}")

    def test_the_search_job_find_saves_is_one_the_page_reads(self):
        sys.path.insert(0, str(jobs_build.TRACKER))
        import postings

        block = re.search(r"```json\n(.*?)```", self.skill_text("job-find", "SKILL.md"), re.DOTALL).group(1)
        data = postings.empty()
        counts = postings.add_searches(data, json.loads(block))
        self.assertEqual((counts["new"], counts["skipped"]), (1, 0))
        self.assertEqual(data["postings"][0]["salary_min"], 150000)

    def test_career_record_stands_alone(self):
        """It is copied to a work computer by itself, so it can't lean on the rest of the kit."""
        self.assertEqual([p.name for p in (jobs_build.KIT / "skills" / "career-record").iterdir()], ["SKILL.md"])
        text = self.skill_text("career-record", "SKILL.md")
        for other in ("job-apply", "scripts/", "references/", "profile.yaml", "examples/"):
            self.assertNotIn(other, text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
