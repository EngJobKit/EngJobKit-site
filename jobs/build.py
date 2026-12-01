"""Build the Jobs section of the site (the root build.py calls this; it can also run alone).

    python jobs/build.py --out site/jobs

It copies the page (web/), the page's Python (tracker/, which it runs in Pyodide) and the sample
postings the Shortlist page can load (the kit's examples/postings.json), and writes skills.json: the
text each Copy skill button on the AI skills page copies, put together from the kit
(job-search/). The page loads Pyodide from ../practice/vendor/, so build the practice section
next to it.

skills.json takes only the files named below, so a reference/ or applications/ folder with
someone's own data in it can never end up on the site.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEB = HERE / "web"
TRACKER = HERE / "tracker"
KIT = HERE / "job-search"
SAMPLE_POSTINGS = KIT / "examples" / "postings.json"

TRACKER_FILES = ("job_tracker.py", "gmail_message.py", "postings.py", "tracker_api.py")
# Each skill's copied text is its SKILL.md followed by every file it names: {the name its text
# uses: the file, relative to the kit}.
# The profile step has no card of its own: job-apply starts with it, career-record ends with it.
PROFILE = {
    "application-profile": "skills/application-profile/SKILL.md",
    "examples/reference/profile.yaml": "examples/reference/profile.yaml",
}
SKILLS = {
    "career-record": PROFILE,
    "resume-review": {},
    "job-find": {},
    "job-apply": {
        **PROFILE,
        "references/written-answers.md": "skills/job-apply/references/written-answers.md",
        "references/ats-notes.md": "skills/job-apply/references/ats-notes.md",
    },
    "job-contacts": {},
    "interview-prep": {
        "research-briefs.md": "skills/interview-prep/research-briefs.md",
        "guide-outline.md": "skills/interview-prep/guide-outline.md",
    },
}
# The block of settings at the top of a SKILL.md, for agents that install it: not part of the text.
FRONTMATTER = re.compile(r"\A---\n.*?\n---\n", re.DOTALL)


def kit_text(rel: str) -> str:
    return FRONTMATTER.sub("", (KIT / rel).read_text(encoding="utf-8")).strip()


def skill_text(skill: str) -> str:
    """Everything an agent needs to run one skill, as one piece of text."""
    parts = [kit_text(f"skills/{skill}/SKILL.md")]
    parts += [f"===== {name} =====\n\n{kit_text(rel)}" for name, rel in SKILLS[skill].items()]
    return "\n\n".join(parts) + "\n"


def write_skills(dest: Path) -> None:
    texts = {skill: skill_text(skill) for skill in SKILLS}
    dest.write_text(json.dumps(texts, ensure_ascii=False), encoding="utf-8")


def build(out: Path) -> None:
    """Write the Jobs section to `out` (replacing what's there)."""
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(WEB, out)
    (out / "py").mkdir()
    for name in TRACKER_FILES:
        shutil.copy(TRACKER / name, out / "py" / name)
    shutil.copy(SAMPLE_POSTINGS, out / "sample-postings.json")
    write_skills(out / "skills.json")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, default=HERE.parent / "site" / "jobs")
    args = parser.parse_args()
    build(args.out)
    print(f"OK: Jobs written to {args.out}")


if __name__ == "__main__":
    main()
