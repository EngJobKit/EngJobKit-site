"""Algorithm problems from algorithms/<id>/ and the algorithms foundations pages.

A problem folder holds problem.json (metadata), statement.md, hints.md, explanation.md,
solution.py (the reference solution), cases.py (the test inputs), checker.py (only when several
answers are right) and tests.json, which tools/build_algo.py generates from cases.py and the
reference. algorithms/README.md documents the format.

A session shows the shown tests only (the examples); Submit runs the hidden ones too and reports
counts for them.

Most problems are one method on `Solution`. A class design (LRU Cache, Min Stack...) instead names
its class and lists its methods, `__init__` first, and each test is a sequence of calls on one
instance, written as LeetCode writes them: [["LRUCache", 2], ["put", 1, 1], ["get", 1]], with
the expected results [None, None, 1].
"""

from __future__ import annotations

import html
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from . import config, pages
from .problems import render_markdown


class ProblemNotFound(KeyError):
    pass


# Helper classes a solution needs for its arguments, put at the top of the starter code (the
# runner builds the inputs with the solution's own classes, so they can be edited freely).
NODE_CLASSES = {
    "listnode": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
    "tree": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
    "graph": """class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
""",
}
NODE_CLASSES["listnodes"] = NODE_CLASSES["listnode"]


@dataclass(frozen=True)
class Problem:
    id: str
    number: int
    title: str
    difficulty: str
    patterns: tuple[str, ...]
    # "def twoSum(self, nums: List[int], target: int) -> List[int]:"; "" for a class design
    signature: str
    path: Path
    adapters: dict = field(default_factory=dict)
    compare: str = "exact"
    foundations: tuple[str, ...] = ()  # "page/section" references into algorithms/foundations
    minutes: int = 30
    # A class design: the class to write and every method's signature, __init__ first.
    class_name: str = "Solution"
    methods: tuple[str, ...] = ()

    @property
    def is_design(self) -> bool:
        return bool(self.methods)

    @property
    def method(self) -> str:
        """The method to write; for a class design, the class."""
        if self.is_design:
            return self.class_name
        return method_name(self.signature)

    @property
    def time_limit(self) -> int:
        return self.minutes * 60

    def public(self) -> dict:
        """Safe to show any time, including during a session."""
        return {
            "id": self.id,
            "number": self.number,
            "title": self.title,
            "difficulty": self.difficulty,
            "patterns": list(self.patterns),
            "minutes": self.minutes,
            "method": self.method,
            "design": self.is_design,
        }

    def runner_options(self) -> dict:
        """How the runner adapts arguments and compares results (see runner.py)."""
        opts = {"normalize": True, "deep_recursion": True, "compare": self.compare}
        if self.is_design:
            if adapters := design_adapters(self):
                opts["adapters"] = adapters
        elif self.adapters:
            opts["adapters"] = self.adapters
        if self.compare == "validator":
            opts["validator"] = (self.path / "checker.py").read_text(encoding="utf-8")
            # The same check in JavaScript, for Java and C++ runs (static/judge.js).
            opts["validator_js"] = (self.path / "checker.js").read_text(encoding="utf-8")
        return opts


def method_name(signature: str) -> str:
    return re.match(r"\s*def\s+(\w+)\s*\(", signature).group(1)


def _params(signature: str) -> list[tuple[str, str]]:
    """[(name, annotation)] of a signature's parameters after self."""
    inner = re.search(r"\((.*)\)", signature).group(1)
    out = []
    depth, start = 0, 0
    parts = []
    for i, ch in enumerate(inner):  # split on top-level commas (list[tuple[int, int]] has more)
        if ch in "[(":
            depth += 1
        elif ch in "])":
            depth -= 1
        elif ch == "," and depth == 0:
            parts.append(inner[start:i])
            start = i + 1
    parts.append(inner[start:])
    for part in parts:
        name, _, annotation = part.partition(":")
        name = name.split("=")[0].strip()
        if name and name != "self":
            out.append((name, annotation.strip()))
    return out


def _returns(signature: str) -> str:
    m = re.search(r"->\s*(.*?)\s*:\s*$", signature)
    return m.group(1) if m else "None"


# The runner's adapter kind for a node type in an annotation (runner.py).
_NODE_KINDS = (("ListNode", "listnode"), ("TreeNode", "tree"), ("Node", "graph"))


def _kind(annotation: str) -> str | None:
    if re.fullmatch(r"list\[\s*ListNode(\s*\|\s*None)?\s*\]", annotation.strip()):
        return "listnodes"
    for name, kind in _NODE_KINDS:
        if re.search(rf"\b{name}\b", annotation):
            return kind
    return None


def design_adapters(problem: Problem) -> dict:
    """A class design's adapters, from its annotations: {"methods": {name: [kind per argument]},
    "results": {name: kind}}, listing only methods that take or return lists, trees or graphs."""
    methods, results = {}, {}
    for sig in problem.methods:
        name = method_name(sig)
        kinds = [_kind(a) for _, a in _params(sig)]
        if any(kinds):
            methods[name] = kinds
        if name != "__init__" and (kind := _kind(_returns(sig))):
            results[name] = kind
    out = {}
    if methods:
        out["methods"] = methods
    if results:
        out["results"] = results
    return out


REQUIRED = ("problem.json", "statement.md", "hints.md", "explanation.md", "solution.py")


def _is_ready(path: Path) -> bool:
    return all((path / name).exists() for name in (*REQUIRED, "tests.json"))


def _load(path: Path) -> Problem:
    data = json.loads((path / "problem.json").read_text(encoding="utf-8"))
    difficulty = data["difficulty"]
    if difficulty not in config.ALGO_MINUTES:
        raise ValueError(f"{path.name}: difficulty must be one of {config.ALGO_DIFFICULTIES}")
    return Problem(
        id=data["id"],
        number=data["number"],
        title=data["title"],
        difficulty=difficulty,
        patterns=tuple(data.get("patterns", ())),
        signature=data.get("signature", ""),
        path=path,
        adapters=data.get("adapters") or {},
        compare=data.get("compare", "exact"),
        foundations=tuple(data.get("foundations", ())),
        minutes=data.get("minutes", config.ALGO_MINUTES[difficulty]),
        class_name=data.get("class_name", "Solution"),
        methods=tuple(data.get("methods", ())),
    )


def list_problems() -> list[Problem]:
    if not config.ALGO_DIR.exists():
        return []
    found = [_load(p) for p in config.ALGO_DIR.iterdir() if p.is_dir() and _is_ready(p)]
    return sorted(found, key=lambda p: p.number)


def get(problem_id: str) -> Problem:
    path = config.ALGO_DIR / problem_id
    if "/" in problem_id or "\\" in problem_id or ".." in problem_id or not _is_ready(path):
        raise ProblemNotFound(problem_id)
    return _load(path)


# -- content -----------------------------------------------------------------------------
def _md(problem: Problem, name: str) -> str:
    return render_markdown((problem.path / name).read_text(encoding="utf-8"))


def statement_html(problem: Problem) -> str:
    return _md(problem, "statement.md")


def hints_html(problem: Problem) -> str:
    return _md(problem, "hints.md")


# explanation.md doesn't repeat the reference solution: an empty ```solution block marks where
# solution.py goes, so the explanation shows the one, fully commented copy.
SOLUTION_MARKER = re.compile(r"^```solution[ \t]*\r?\n```[ \t]*$", re.M)


def expand_solution(text: str, code: str) -> str:
    """explanation.md with its ```solution marker replaced by solution.py as a python block."""
    block = "```python\n" + code.strip("\n") + "\n```"
    return SOLUTION_MARKER.sub(lambda _: block, text)


# Stands in for the solution while the markdown renders.
_SOLUTION_SLOT = "SOLUTION-GOES-HERE"


def explanation_html(problem: Problem) -> str:
    """The explanation with the solution in every language it has. The app shows the reader's
    language and tabs for the others (common.js); without JavaScript they fold open."""
    text = (problem.path / "explanation.md").read_text(encoding="utf-8")
    body = render_markdown(SOLUTION_MARKER.sub(_SOLUTION_SLOT, text))
    return body.replace(f"<p>{_SOLUTION_SLOT}</p>", langs_html(references(problem)))


LANGUAGE_NAMES = {"python": "Python", "java": "Java", "cpp": "C++"}


def langs_html(code: dict[str, str]) -> str:
    """One piece of code in several languages, the first one open."""
    parts = [
        f'<details data-lang="{lang}"{"" if i else " open"}><summary>{LANGUAGE_NAMES[lang]}'
        f'</summary><pre><code class="language-{lang}">{html.escape(text)}</code></pre></details>'
        for i, (lang, text) in enumerate(code.items())
    ]
    return f'<div class="solution-block">{"".join(parts)}</div>'


def references(problem: Problem) -> dict[str, str]:
    """The reference solution in each language that has one: {"python": code, "java": ...}."""
    return read_references(problem.path)


def read_references(folder: Path) -> dict[str, str]:
    files = {"python": "solution.py", "java": "solution.java", "cpp": "solution.cpp"}
    return {
        lang: (folder / name).read_text(encoding="utf-8")
        for lang, name in files.items()
        if (folder / name).exists()
    }


def solution_code(problem: Problem) -> str:
    return (problem.path / "solution.py").read_text(encoding="utf-8")


def foundations_dir() -> Path:
    return config.ALGO_DIR / "foundations"


def foundation_links(problem: Problem) -> list[dict]:
    return pages.links(foundations_dir(), "#/algo/learn", problem.foundations)


# -- tests -------------------------------------------------------------------------------
def _test_data(problem: Problem) -> dict:
    return json.loads((problem.path / "tests.json").read_text(encoding="utf-8"))


def tests(problem: Problem, include_hidden: bool) -> list[dict]:
    """Runner tests: one step each, calling the method with the case's arguments."""
    data = _test_data(problem)
    out = []
    for visibility in ("shown", "hidden") if include_hidden else ("shown",):
        for case in data[visibility]:
            test = {
                "id": case["id"],
                "name": case.get("name") or case["id"],
                "visibility": visibility,
            }
            if problem.is_design:
                # The first call constructs the class; the rest are its methods.
                (_, *init), *calls = case["ops"]
                test["init"] = init
                test["steps"] = [
                    {"call": name, "args": args, "expect": expect}
                    for (name, *args), expect in zip(calls, case["expect"][1:], strict=True)
                ]
            else:
                test["steps"] = [
                    {"call": problem.method, "args": case["args"], "expect": case["expect"]}
                ]
            if case.get("limit_ms"):
                test["limit_ms"] = case["limit_ms"]
            out.append(test)
    return out


def shown_cases(problem: Problem) -> list[dict]:
    """The examples a session shows before anything runs: name, arguments (a class design: its
    calls), expected result."""
    key = "ops" if problem.is_design else "args"
    return [
        {"id": c["id"], "name": c.get("name") or c["id"], key: c[key], "expect": c["expect"]}
        for c in _test_data(problem)["shown"]
    ]


def param_names(problem: Problem) -> list[str]:
    """The method's parameter names (a class design: its constructor's)."""
    signature = problem.methods[0] if problem.is_design else problem.signature
    return [name for name, _ in _params(signature)]


def starter_code(problem: Problem) -> str:
    """solution.py for a new session: typing imports, node classes, the empty method (or class)."""
    signatures = problem.methods if problem.is_design else (problem.signature,)
    typing = [n for n in ("List", "Optional") if any(f"{n}[" in s for s in signatures)]
    parts = [f"from typing import {', '.join(typing)}\n" if typing else ""]
    if problem.is_design:
        adapters = design_adapters(problem)
        kinds = [
            *(k for ks in adapters.get("methods", {}).values() for k in ks),
            *adapters.get("results", {}).values(),
        ]
    else:
        kinds = [*(problem.adapters.get("args") or []), problem.adapters.get("result")]
    seen = set()
    for kind in kinds:
        cls = NODE_CLASSES.get(kind)
        if cls and cls not in seen:
            seen.add(cls)
            parts.append(cls)
    if problem.is_design:
        body = "\n".join(f"    {sig.strip()}\n        pass\n" for sig in problem.methods)
        parts.append(f"class {problem.class_name}:\n{body}")
    else:
        parts.append(f"class Solution:\n    {problem.signature.strip()}\n        pass\n")
    return "\n\n".join(p for p in parts if p).replace("\n\n\n\n", "\n\n\n")


HELPERS = {
    "listnode": "make_list",
    "listnodes": "make_lists",
    "tree": "make_tree",
    "graph": "make_graph",
}
SHOW = {"listnode": "list_values", "tree": "tree_values", "graph": "graph_values"}


def scratch_starter(problem: Problem) -> str:
    """scratch.py for a new session: calls the method on the first example and prints the result.

    Problems on linked lists, trees or graphs import builders from helpers.py (scratch_helpers.py,
    copied next to solution.py when scratch runs).
    """
    first = next(iter(_test_data(problem)["shown"]), None)
    if problem.is_design:
        return _design_scratch(problem, first)
    arg_kinds = list(problem.adapters.get("args") or [])
    in_place = problem.adapters.get("check") == "arg0"
    shown_kind = arg_kinds[0] if in_place and arg_kinds else problem.adapters.get("result")
    needed = [HELPERS[k] for k in arg_kinds if k in HELPERS]
    if shown_kind in SHOW:
        needed.append(SHOW[shown_kind])
    lines = ["# Scratch: try your solution here. Run executes this file and shows what it prints."]
    if needed:
        names = ", ".join(dict.fromkeys(needed))
        lines.append(f"from helpers import {names}  # build lists, trees and graphs from lists")
    lines += ["from solution import *  # noqa: F403", ""]
    if first is None:
        return "\n".join(lines) + "\n"
    names = param_names(problem)[: len(first["args"])]
    for i, (name, value) in enumerate(zip(names, first["args"], strict=False)):
        kind = arg_kinds[i] if i < len(arg_kinds) else None
        built = f"{HELPERS[kind]}({value!r})" if kind in HELPERS else repr(value)
        lines.append(f"{name} = {built}")
    call = f"Solution().{problem.method}({', '.join(names)})"
    if in_place:
        lines += [call, f"print({SHOW.get(shown_kind, '')}({names[0]}))"]
    elif shown_kind in SHOW:
        lines += [f"result = {call}", f"print({SHOW[shown_kind]}(result))"]
    else:
        lines += [f"result = {call}", "print(result)"]
    lines.append(f"# expected: {first['expect']!r}")
    return "\n".join(lines) + "\n"


def _design_scratch(problem: Problem, first: dict | None) -> str:
    """scratch.py for a class design: the first example's calls, printing what each returns."""
    adapters = design_adapters(problem)
    kinds = adapters.get("methods", {})
    results = adapters.get("results", {})
    returns = {method_name(s): _returns(s) for s in problem.methods}
    needed = [HELPERS[k] for ks in kinds.values() for k in ks if k in HELPERS]
    needed += [SHOW[k] for k in results.values() if k in SHOW]
    lines = ["# Scratch: try your class here. Run executes this file and shows what it prints."]
    if needed:
        names = ", ".join(dict.fromkeys(needed))
        lines.append(f"from helpers import {names}  # build lists, trees and graphs from lists")
    lines += ["from solution import *  # noqa: F403", ""]
    if first is None:
        return "\n".join(lines) + "\n"

    def call_args(name: str, args: list) -> str:
        ks = kinds.get(name, [])
        return ", ".join(
            f"{HELPERS[ks[i]]}({a!r})" if i < len(ks) and ks[i] in HELPERS else repr(a)
            for i, a in enumerate(args)
        )

    # MinStack -> min_stack, LRUCache -> lru_cache
    words = r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])"
    obj = re.sub(words, "_", problem.class_name).lower()
    if obj == "solution" or not obj.isidentifier():
        obj = "obj"
    (_, *init), *calls = first["ops"]
    lines.append(f"{obj} = {problem.class_name}({call_args('__init__', init)})")
    for (name, *args), expect in zip(calls, first["expect"][1:], strict=True):
        call = f"{obj}.{name}({call_args(name, args)})"
        if returns.get(name) == "None":
            lines.append(call)
        elif name in results and results[name] in SHOW:
            lines.append(f"print({SHOW[results[name]]}({call}))  # expected: {expect!r}")
        else:
            lines.append(f"print({call})  # expected: {expect!r}")
    return "\n".join(lines) + "\n"
