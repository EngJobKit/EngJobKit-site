"""job-apply's batch driver (apply.py) runs any headless AI agent: the command comes from
$JOB_SEARCH_AGENT, and the step's answer is the last JSON object with the right keys in the
agent's output, however the agent wraps it. Its agents can't ask questions, so it reads where the
reference folder and profile are from job-paths.json, which the job-apply skill saves."""

from __future__ import annotations

import importlib.util
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "jobs" / "job-search" / "skills" / "job-apply" / "scripts" / "apply.py"
spec = importlib.util.spec_from_file_location("apply_driver", SCRIPT)
A = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = A  # @dataclass looks its module up here
spec.loader.exec_module(A)

KEYS = ["questions", "summary"]


class LastJson(unittest.TestCase):
    def test_answer_at_the_end_of_free_text(self):
        out = 'Filled the form.\n{"questions": 3, "summary": "all fields but salary"}\n'
        self.assertEqual(A.last_json(out, KEYS), {"questions": 3, "summary": "all fields but salary"})

    def test_last_matching_object_wins_and_others_are_ignored(self):
        out = '{"questions": 1, "summary": "draft"} then {"note": "x"} and {"questions": 2, "summary": "final"}'
        self.assertEqual(A.last_json(out, KEYS)["summary"], "final")

    def test_answer_inside_a_wrapper(self):
        wrapped = json.dumps({"type": "result", "result": 'Done.\n```json\n{"questions": 2, "summary": "ok"}\n```'})
        self.assertEqual(A.last_json(wrapped, KEYS), {"questions": 2, "summary": "ok"})
        nested = json.dumps({"output": {"answer": {"questions": 4, "summary": "nested"}}})
        self.assertEqual(A.last_json(nested, KEYS)["questions"], 4)

    def test_no_answer(self):
        self.assertIsNone(A.last_json("I couldn't finish: sign-in page.", KEYS))
        self.assertIsNone(A.last_json('{"questions": 2}', KEYS))
        self.assertIsNone(A.last_json("{not json", KEYS))


class AgentCommand(unittest.TestCase):
    def test_unset_says_how_to_set_it(self):
        with mock.patch.dict(os.environ, {}, clear=True), self.assertRaises(SystemExit) as cm:
            A.agent_command("hi")
        self.assertIn("JOB_SEARCH_AGENT", str(cm.exception))

    def test_prompt_goes_on_stdin_or_in_place_of_the_placeholder(self):
        with mock.patch.dict(os.environ, {"JOB_SEARCH_AGENT": '["my-agent-x", "--headless"]'}):
            self.assertEqual(A.agent_command("hi"), (["my-agent-x", "--headless"], "hi"))
        with mock.patch.dict(os.environ, {"JOB_SEARCH_AGENT": 'my-agent-x --ask "{prompt}"'}):
            self.assertEqual(A.agent_command("hi there"), (["my-agent-x", "--ask", "hi there"], None))

    def test_a_bad_setting_is_refused(self):
        for bad in ('["my-agent", 3]', "[]", '["unclosed'):
            with mock.patch.dict(os.environ, {"JOB_SEARCH_AGENT": bad}), self.assertRaises(SystemExit):
                A.agent_command("hi")


class RunAgent(unittest.TestCase):
    """A stand-in agent: a Python script that reads the prompt and prints an answer."""

    def run_stub(self, body: str):
        with tempfile.TemporaryDirectory() as d:
            stub = Path(d) / "agent.py"
            stub.write_text(body, encoding="utf-8")
            (Path(d) / "reference").mkdir()
            env = {"JOB_SEARCH_AGENT": json.dumps([sys.executable, str(stub)]), "JOB_SEARCH_DIR": d}
            with mock.patch.dict(os.environ, env):
                return A.run_agent(A.App(url="https://jobs.example.com/1"), "fill", "Fill the form.",
                                   SimpleNamespace(timeout=1))

    def test_the_prompt_asks_for_the_schema_and_the_answer_is_read(self):
        answer = {"status": "ready-for-review", "ats": "Lever", "written_questions": 0, "needs_you": [],
                  "tracker_note": "salary left blank"}
        out, error = self.run_stub(
            "import sys, json\n"
            "prompt = sys.stdin.read()\n"
            "assert 'JSON Schema' in prompt and '\"tracker_note\"' in prompt, prompt\n"
            "print('working...')\n"
            f"print(json.dumps({answer!r}))\n")
        self.assertEqual((out, error), (answer, ""))

    def test_a_failed_agent_reports_why(self):
        out, error = self.run_stub("import sys\nprint('blocked by a sign-in page')\nsys.exit(2)\n")
        self.assertIsNone(out)
        self.assertIn("agent exited 2", error)
        self.assertIn("blocked by a sign-in page", error)


class UserPaths(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "job-search"
        self.home.mkdir()
        env = mock.patch.dict(os.environ, {"JOB_SEARCH_DIR": str(self.home)})
        env.start()
        self.addCleanup(env.stop)

    def save(self, text: str):
        (self.home / "job-paths.json").write_text(text, encoding="utf-8-sig")

    def test_defaults_to_the_reference_folder_in_the_job_search_folder(self):
        self.assertEqual(A.user_paths(), (self.home / "reference", self.home / "reference" / "profile.yaml"))

    def test_reads_the_saved_places_wherever_they_are(self):
        docs, profile = self.home.parent / "career", self.home.parent / "private" / "me.yaml"
        self.save(json.dumps({"reference_folder": docs.as_posix(), "profile": profile.as_posix()}))
        self.assertEqual(A.user_paths(), (docs, profile))
        self.save(json.dumps({"reference_folder": "docs"}))
        self.assertEqual(A.user_paths(), (self.home / "docs", self.home / "docs" / "profile.yaml"))

    def test_a_broken_file_is_named(self):
        for bad in ("{not json", "[]"):
            self.save(bad)
            with self.assertRaises(SystemExit) as cm:
                A.user_paths()
            self.assertIn("job-paths.json", str(cm.exception))

    def run_a_step(self):
        app = A.App(url="https://jobs.example.com/1", folder=self.home / "applications" / "x")
        app.folder.mkdir(parents=True, exist_ok=True)
        prompts = []

        def agent(app, phase, prompt, args):
            prompts.append(prompt)
            return None, "stub"

        with mock.patch.object(A, "run_agent", agent), mock.patch.object(A, "say"):
            A.run_phase(app, "read", SimpleNamespace(retries=0))
        return prompts

    def test_no_agent_starts_without_a_profile(self):
        with self.assertRaises(SystemExit) as cm:
            self.run_a_step()
        self.assertIn("Run /job-apply once", str(cm.exception))

    def test_the_agent_is_told_where_they_are(self):
        docs = self.home.parent / "career"
        docs.mkdir()
        (docs / "profile.yaml").write_text("identity: {}\n", encoding="utf-8")
        self.save(json.dumps({"reference_folder": docs.as_posix()}))
        (prompt,) = self.run_a_step()
        self.assertIn(f"profile is {docs / 'profile.yaml'} and their reference folder is {docs}", prompt)


class DataFolder(unittest.TestCase):
    def test_a_job_search_folder_needs_no_profile_in_it(self):
        old = os.getcwd()
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("JOB_SEARCH_DIR", None)
            (Path(d) / "job-paths.json").write_text("{}", encoding="utf-8")
            os.chdir(d)
            try:
                self.assertTrue(A.tracker.data_dir().samefile(d))
            finally:
                os.chdir(old)


if __name__ == "__main__":
    unittest.main()
