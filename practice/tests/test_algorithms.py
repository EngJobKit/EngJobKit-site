"""The algorithms loader (fixture set) and checks over the real problem set in algorithms/."""

from __future__ import annotations

import json
import shutil
import unittest

from support import EnvCase

from engjobkit import algorithms, config, execution, pages

REAL = algorithms.list_problems()  # loaded before any test patches config.ALGO_DIR


class LoaderTests(EnvCase):
    def _rewrite_meta(self, problem_id, **changes):
        path = config.ALGO_DIR / problem_id / "problem.json"
        meta = json.loads(path.read_text(encoding="utf-8"))
        path.write_text(json.dumps({**meta, **changes}), encoding="utf-8")

    def test_problems_load_in_order_and_unfinished_ones_are_skipped(self):
        self.assertEqual(
            [p.id for p in algorithms.list_problems()], ["x01_pair_sum", "x02_reverse_list"]
        )
        draft = config.ALGO_DIR / "x03_draft"  # problem.json only, as a skeleton starts out
        draft.mkdir()
        shutil.copy(config.ALGO_DIR / "x01_pair_sum" / "problem.json", draft / "problem.json")
        self.assertEqual(len(algorithms.list_problems()), 2)
        for bad in ("x03_draft", "../x01_pair_sum", "x01_pair_sum/..", "nope"):
            with self.assertRaises(algorithms.ProblemNotFound, msg=bad):
                algorithms.get(bad)

    def test_public_fields_and_time_limits(self):
        pair = algorithms.get("x01_pair_sum")
        self.assertEqual(
            pair.public(),
            {
                "id": "x01_pair_sum",
                "number": 1,
                "title": "Pair Sum (test fixture)",
                "difficulty": "Easy",
                "patterns": ["Hashing"],
                "minutes": 20,
                "method": "pairSum",
                "design": False,
            },
        )
        self.assertEqual(pair.time_limit, 20 * 60)
        self.assertEqual(algorithms.get("x02_reverse_list").time_limit, 30 * 60)
        self._rewrite_meta("x01_pair_sum", minutes=25)
        self.assertEqual(algorithms.get("x01_pair_sum").time_limit, 25 * 60)
        self._rewrite_meta("x01_pair_sum", difficulty="Impossible")
        with self.assertRaises(ValueError):
            algorithms.get("x01_pair_sum")

    def test_tests_and_examples(self):
        pair = algorithms.get("x01_pair_sum")
        shown = algorithms.tests(pair, include_hidden=False)
        self.assertEqual([t["visibility"] for t in shown], ["shown", "shown"])
        everything = algorithms.tests(pair, include_hidden=True)
        self.assertEqual(len(everything), 5)
        self.assertEqual(
            everything[2]["steps"],
            [{"call": "pairSum", "args": [[-3, 4, 3, 90], 0], "expect": [0, 2]}],
        )
        self.assertEqual(
            algorithms.shown_cases(pair)[0],
            {"id": "s1", "name": "Example 1", "args": [[2, 7, 11, 15], 9], "expect": [0, 1]},
        )
        self.assertEqual(algorithms.param_names(pair), ["nums", "target"])

    def test_starter_code_and_scratch(self):
        pair = algorithms.get("x01_pair_sum")
        self.assertEqual(
            algorithms.starter_code(pair),
            "class Solution:\n"
            "    def pairSum(self, nums: list[int], target: int) -> list[int]:\n"
            "        pass\n",
        )
        rev = algorithms.get("x02_reverse_list")
        starter = algorithms.starter_code(rev)
        self.assertTrue(starter.startswith("from typing import Optional\n"))
        self.assertIn("class ListNode:", starter)
        compile(starter, "starter", "exec")
        scratch = algorithms.scratch_starter(rev)
        self.assertIn("head = make_list([1, 2, 3])", scratch)
        self.assertIn("print(list_values(result))", scratch)
        self.assertIn("# expected: [3, 2, 1]", scratch)

    def test_runner_options(self):
        self.assertEqual(
            algorithms.get("x02_reverse_list").runner_options(),
            {
                "normalize": True,
                "deep_recursion": True,
                "compare": "exact",
                "adapters": {"args": ["listnode"], "result": "listnode"},
            },
        )
        self._rewrite_meta("x01_pair_sum", compare="validator")
        checker = "def check(args, expect, actual):\n    return True\n"
        checker_js = "function check(args, expect, actual) {\n  return true;\n}\n"
        (config.ALGO_DIR / "x01_pair_sum" / "checker.py").write_text(checker, encoding="utf-8")
        (config.ALGO_DIR / "x01_pair_sum" / "checker.js").write_text(checker_js, encoding="utf-8")
        opts = algorithms.get("x01_pair_sum").runner_options()
        self.assertEqual((opts["validator"], opts["validator_js"]), (checker, checker_js))

    def test_foundation_links_resolve_and_unknown_ones_are_dropped(self):
        links = algorithms.foundation_links(algorithms.get("x01_pair_sum"))
        self.assertEqual(
            [(f["title"], f["page_title"], f["href"]) for f in links],
            [
                ("Hashing", "Basics", "#/algo/learn/basics/hashing"),
                ("Basics", "Basics", "#/algo/learn/basics"),
            ],
        )
        folder = algorithms.foundations_dir()
        self.assertEqual(pages.links(folder, "#/algo/learn", ["basics/nope", "nope"]), [])


MIN_STACK = """class MinStack:
    def __init__(self, cap: int) -> None:
        self.items = []

    def push(self, val: int) -> None:
        self.items.append((val, min(val, self.items[-1][1]) if self.items else val))

    def pop(self) -> None:
        self.items.pop()

    def getMin(self) -> int:
        return self.items[-1][1]
"""


class DesignTests(EnvCase):
    """A class design: a class with several methods, each test a sequence of calls."""

    def setUp(self):
        super().setUp()
        folder = config.ALGO_DIR / "x03_min_stack"
        folder.mkdir()
        meta = {
            "id": "x03_min_stack",
            "number": 3,
            "title": "Min Stack (test fixture)",
            "difficulty": "Medium",
            "patterns": ["Design"],
            "class_name": "MinStack",
            "methods": [
                "def __init__(self, cap: int) -> None:",
                "def push(self, val: int) -> None:",
                "def pop(self) -> None:",
                "def getMin(self) -> int:",
            ],
        }
        (folder / "problem.json").write_text(json.dumps(meta), encoding="utf-8")
        for name in ("statement.md", "hints.md", "explanation.md"):
            (folder / name).write_text("Text.\n", encoding="utf-8")
        (folder / "solution.py").write_text(MIN_STACK, encoding="utf-8")
        ops = [["MinStack", 9], ["push", 5], ["push", 2], ["getMin"], ["pop"], ["getMin"]]
        tests = {
            "shown": [
                {
                    "id": "s1",
                    "name": "Example 1",
                    "ops": ops,
                    "expect": [None, None, None, 2, None, 5],
                }
            ],
            "hidden": [
                {
                    "id": "h1",
                    "name": "Hidden 1",
                    "ops": [["MinStack", 1], ["push", -4], ["getMin"]],
                    "expect": [None, None, -4],
                    "limit_ms": 1000,
                }
            ],
        }
        (folder / "tests.json").write_text(json.dumps(tests), encoding="utf-8")
        self.problem = algorithms.get("x03_min_stack")

    def test_the_class_and_its_methods_replace_the_signature(self):
        p = self.problem
        self.assertTrue(p.is_design)
        self.assertEqual((p.public()["method"], p.public()["design"]), ("MinStack", True))
        self.assertEqual(algorithms.param_names(p), ["cap"])
        self.assertNotIn("adapters", p.runner_options())  # plain values only

    def test_each_test_constructs_then_calls(self):
        test = algorithms.tests(self.problem, include_hidden=True)[0]
        self.assertEqual(test["init"], [9])
        self.assertEqual(
            [(s["call"], s["args"], s["expect"]) for s in test["steps"]],
            [
                ("push", [5], None),
                ("push", [2], None),
                ("getMin", [], 2),
                ("pop", [], None),
                ("getMin", [], 5),
            ],
        )
        self.assertIn("ops", algorithms.shown_cases(self.problem)[0])

    def test_starter_and_scratch(self):
        starter = algorithms.starter_code(self.problem)
        self.assertTrue(starter.startswith("class MinStack:\n    def __init__(self, cap: int)"))
        self.assertIn("    def getMin(self) -> int:\n        pass\n", starter)
        compile(starter, "starter", "exec")
        scratch = algorithms.scratch_starter(self.problem)
        self.assertIn("min_stack = MinStack(9)\nmin_stack.push(5)\n", scratch)
        self.assertIn("print(min_stack.getMin())  # expected: 2", scratch)

    def test_a_tree_argument_gets_its_adapter_from_the_annotation(self):
        methods = ("def __init__(self, root: TreeNode | None) -> None:", "def next(self) -> int:")
        problem = algorithms.Problem(
            id="x",
            number=1,
            title="x",
            difficulty="Easy",
            patterns=(),
            signature="",
            path=config.ALGO_DIR,
            class_name="BSTIterator",
            methods=methods,
        )
        self.assertEqual(algorithms.design_adapters(problem), {"methods": {"__init__": ["tree"]}})
        self.assertIn("class TreeNode:", algorithms.starter_code(problem))

    def test_the_runner_makes_the_calls_on_one_object(self):
        tests = algorithms.tests(self.problem, include_hidden=True)
        options = self.problem.runner_options()
        run = execution.run_tests(self.tmp_path / "ok", MIN_STACK, "MinStack", tests, options)
        self.assertTrue(all(r["passed"] for r in run.results.values()), run.results)
        wrong = MIN_STACK.replace("return self.items[-1][1]", "return self.items[0][0]")
        run = execution.run_tests(self.tmp_path / "bad", wrong, "MinStack", tests, options)
        result = run.results["s1"]
        self.assertFalse(result["passed"])
        self.assertEqual(result["failed_step"], 2)  # the first getMin returns 5, not 2
        self.assertEqual([s["ok"] for s in result["steps"]], [True, True, False])
        self.assertEqual(
            (result["steps"][2]["call"], result["steps"][2]["actual"]), ("getMin", "5")
        )

    def test_a_tests_limit_covers_all_its_calls(self):
        slow = MIN_STACK.replace(
            "    def push(self, val: int) -> None:\n",
            "    def push(self, val: int) -> None:\n        __import__('time').sleep(0.03)\n",
        )
        ops = [["MinStack", 1]] + [["push", i] for i in range(4)]
        tests = [
            {
                "id": "h1",
                "name": "slow",
                "init": [1],
                "limit_ms": 100,
                "steps": [{"call": "push", "args": [i], "expect": None} for i in range(4)],
            }
        ]
        self.assertEqual(len(ops), 5)
        run = execution.run_tests(self.tmp_path / "slow", slow, "MinStack", tests, {})
        result = run.results["h1"]
        self.assertFalse(result["passed"])  # each call is fast; together they are not
        self.assertTrue(result["error"].startswith("Too slow"), result["error"])


class RealCatalogueTests(unittest.TestCase):
    """Every built problem in algorithms/ (a problem without tests.json isn't listed)."""

    def test_problems_are_complete(self):
        self.assertGreaterEqual(len(REAL), 15)
        numbers = [p.number for p in REAL]
        self.assertEqual(len(numbers), len(set(numbers)))
        for p in REAL:
            with self.subTest(problem=p.id):
                self.assertEqual(p.path.name, p.id)
                self.assertTrue(p.patterns)
                shown = algorithms.tests(p, include_hidden=False)
                everything = algorithms.tests(p, include_hidden=True)
                self.assertTrue(shown)
                self.assertGreater(len(everything), len(shown))  # some hidden tests
                self.assertTrue(algorithms.foundation_links(p))  # links into the foundations
                compile(algorithms.starter_code(p), p.id, "exec")
                compile(algorithms.scratch_starter(p), p.id, "exec")


if __name__ == "__main__":
    unittest.main()
