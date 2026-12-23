"""Build and check algorithm problems: writes algorithms/<id>/tests.json from cases.py.

    python tools/build_algo.py                  # every problem
    python tools/build_algo.py a01_two_sum ...  # some problems
    python tools/build_algo.py --check          # verify tests.json is current; write nothing

For each problem it:
1. checks the folder has every file and problem.json is valid;
2. computes each case's expected result with the reference solution (solution.py); a case that
   states its own "expect" must agree with the reference;
3. compares the reference with brute() (when cases.py has one) on every case and on
   random_cases();
4. writes tests.json;
5. runs the reference through the real test runner (it must pass every test, inside each test's
   time limit), runs the starter code (it must fail something) and runs the scratch starter;
6. checks the markdown renders without diagram errors.

A class design's case is its calls instead of arguments: {"ops": [["MinStack"], ["push", 3],
["top"]]}, or the bare list. Its brute and naive are classes with the design's methods (Brute,
Naive), and random_cases() yields lists of calls.

The format is described in algorithms/README.md.
"""

from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import random
import re
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engjobkit import algorithms, config, execution, runner  # noqa: E402
from engjobkit.problems import render_markdown  # noqa: E402

KINDS = {None, "listnode", "listnodes", "tree", "graph"}
RESULT_KINDS = {None, "listnode", "tree", "graph"}
COMPARES = {"exact", "unordered", "unordered_nested", "validator"}
RANDOM_SEED = 20261117
HELPERS_FILE = ROOT / "engjobkit" / "scratch_helpers.py"
GENERATED_NOTE = "by tools/build_algo.py from cases.py and solution.py; do not edit"


class BuildError(Exception):
    pass


def keep_full_speed() -> None:
    """Opt this process out of Windows power throttling (EcoQoS). After a process has been idle
    for a few seconds, for example waiting for the runner, Windows can run it 5 to 15 times
    slower, and the reference's timings become meaningless. Does nothing on other systems."""
    if sys.platform != "win32":
        return
    import ctypes
    from ctypes import wintypes

    class ThrottlingState(ctypes.Structure):  # PROCESS_POWER_THROTTLING_STATE
        _fields_ = [(name, wintypes.ULONG) for name in ("Version", "ControlMask", "StateMask")]

    try:
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.GetCurrentProcess.restype = wintypes.HANDLE
        state = ThrottlingState(1, 1, 0)  # version 1; EXECUTION_SPEED; 0 = never throttle
        process = wintypes.HANDLE(kernel32.GetCurrentProcess())
        # 4 is ProcessPowerThrottling. Windows before 10 lacks the call: then nothing changes.
        kernel32.SetProcessInformation(process, 4, ctypes.byref(state), ctypes.sizeof(state))
    except (AttributeError, OSError):
        pass


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def jsonable(value):
    """Round-trip through JSON: tuples become lists, and anything else unsupported fails."""
    try:
        return json.loads(json.dumps(value))
    except (TypeError, ValueError) as exc:
        raise BuildError(f"not JSON-serialisable: {value!r} ({exc})") from None


def normalize_case(case, where: str, design: Problem | None = None) -> dict:
    if design is not None:
        return normalize_design_case(case, where, design)
    if isinstance(case, tuple):
        case = {"args": case}
    if not isinstance(case, dict) or not isinstance(case.get("args"), (tuple, list)):
        raise BuildError(
            f"{where}: a case is a tuple of arguments, or a dict with 'args' (a tuple). "
            "Wrap a single argument as (x,)."
        )
    out = {"args": jsonable(list(case["args"]))}
    for key in ("name", "expect", "limit_ms"):
        if key in case:
            out[key] = case[key]
    unknown = set(case) - {"args", "name", "expect", "limit_ms"}
    if unknown:
        raise BuildError(f"{where}: unknown keys {sorted(unknown)}")
    return out


def normalize_design_case(case, where: str, prob: Problem) -> dict:
    """A class design's case: {"ops": [[class, *args], [method, *args], ...], ...} or the list."""
    if isinstance(case, (list, tuple)):
        case = {"ops": case}
    if not isinstance(case, dict) or not isinstance(case.get("ops"), (list, tuple)):
        raise BuildError(
            f"{where}: a class design's case is its list of calls, or a dict with 'ops' (that "
            'list): [["MinStack"], ["push", 3], ["top"]]'
        )
    unknown = set(case) - {"ops", "name", "expect", "limit_ms"}
    if unknown:
        raise BuildError(f"{where}: unknown keys {sorted(unknown)}")
    ops = jsonable([list(op) for op in case["ops"]])
    if not ops or not ops[0] or ops[0][0] != prob.class_name:
        raise BuildError(f"{where}: the first call constructs the class: [{prob.class_name!r}]")
    for i, op in enumerate(ops):
        name = "__init__" if i == 0 else (op[0] if op else None)
        if name not in prob.params or (i and name == "__init__"):
            raise BuildError(f"{where}: call {i} {op!r} names no method of {prob.class_name}")
        if len(op) - 1 != len(prob.params[name]):
            raise BuildError(
                f"{where}: call {i} {op!r} passes {len(op) - 1} arguments; {name} takes "
                f"{len(prob.params[name])}"
            )
    out = {"ops": ops}
    for key in ("name", "expect", "limit_ms"):
        if key in case:
            out[key] = case[key]
    if "expect" in out and len(out["expect"]) != len(ops):
        raise BuildError(f"{where}: expect needs one entry per call (None for the constructor)")
    return out


DEF = r"\s*def\s+\w+\s*\(\s*self\b.*\)\s*(->.*)?:\s*$"


def validate_meta(path: Path) -> dict:
    missing = [n for n in (*algorithms.REQUIRED, "cases.py") if not (path / n).exists()]
    if missing:
        raise BuildError(f"missing files: {', '.join(missing)}")
    meta = json.loads((path / "problem.json").read_text(encoding="utf-8"))
    design = "methods" in meta
    needed = ("class_name", "methods") if design else ("signature",)
    for key in ("id", "number", "title", "difficulty", "patterns", *needed):
        if key not in meta:
            raise BuildError(f"problem.json needs {key!r}")
    if meta["id"] != path.name:
        raise BuildError(f"problem.json id {meta['id']!r} must equal the folder name")
    if meta["difficulty"] not in config.ALGO_MINUTES:
        raise BuildError(f"difficulty must be one of {config.ALGO_DIFFICULTIES}")
    if design:
        validate_design(meta)
        return meta
    if not re.match(DEF, meta["signature"]):
        raise BuildError("signature must look like 'def name(self, a: int) -> int:'")
    adapters = meta.get("adapters") or {}
    if set(adapters) - {"args", "result", "check"}:
        raise BuildError("adapters takes 'args', 'result' and 'check'")
    if any(k not in KINDS for k in adapters.get("args", [])):
        raise BuildError(f"adapter kinds are {sorted(k for k in KINDS if k)} or null")
    if adapters.get("result") not in RESULT_KINDS:
        raise BuildError(f"result adapter must be one of {sorted(k for k in RESULT_KINDS if k)}")
    if adapters.get("check", "result") not in ("result", "arg0"):
        raise BuildError("adapters.check is 'result' or 'arg0'")
    compare = meta.get("compare", "exact")
    if compare not in COMPARES:
        raise BuildError(f"compare must be one of {sorted(COMPARES)}")
    if compare == "validator":
        for name in ("checker.py", "checker.js"):
            if not (path / name).exists():
                raise BuildError(
                    f"compare 'validator' needs {name}: checker.py and checker.js hold the same "
                    "check(args, expect, actual), for Python and for Java and C++"
                )
    return meta


def validate_design(meta: dict) -> None:
    """A class design: class_name, methods (__init__ first), no signature or adapters; results
    compared exactly."""
    if not re.fullmatch(r"[A-Z]\w*", meta["class_name"]) or meta["class_name"] == "Solution":
        raise BuildError("class_name is the class to write, like 'MinStack'")
    methods = meta["methods"]
    if not methods or not all(isinstance(m, str) and re.match(DEF, m) for m in methods):
        raise BuildError("methods are signatures like 'def push(self, val: int) -> None:'")
    names = [algorithms.method_name(m) for m in methods]
    if names[0] != "__init__" or "__init__" in names[1:] or len(set(names)) != len(names):
        raise BuildError("methods lists __init__ first, then each method once")
    for m in methods:
        for name, annotation in algorithms._params(m):
            if not annotation:
                raise BuildError(f"{m.strip()}: annotate {name}; the other languages need types")
        if "->" not in m:
            raise BuildError(f"{m.strip()}: give the return type (-> None if nothing)")
    for key in ("signature", "adapters", "java_return"):
        if key in meta:
            raise BuildError(
                f"a class design has no {key!r}: the methods' annotations say it all"
                + (" (java_returns maps a method to its Java type)" if key == "java_return" else "")
            )
    if meta.get("compare", "exact") != "exact":
        raise BuildError("a class design compares each call's result exactly")
    returns = meta.get("java_returns") or {}
    if set(returns) - set(names[1:]):
        raise BuildError("java_returns maps method names to Java return types")


class Problem:
    """One problem folder being built."""

    def __init__(self, path: Path):
        self.path = path
        self.meta = validate_meta(path)
        self.adapters = self.meta.get("adapters") or {}
        self.arg_kinds = list(self.adapters.get("args") or [])
        self.is_design = "methods" in self.meta
        if self.is_design:
            self.class_name = self.meta["class_name"]
            methods = tuple(self.meta["methods"])
            self.params = {algorithms.method_name(m): algorithms._params(m) for m in methods}
            self.design = algorithms.design_adapters(SimpleNamespace(methods=methods))
        else:
            self.method = algorithms.method_name(self.meta["signature"])
        tag = path.name
        self.reference = load_module(path / "solution.py", f"_ref_{tag}")
        self.cases = load_module(path / "cases.py", f"_cases_{tag}")
        self.options = {"compare": self.meta.get("compare", "exact"), "normalize": True}
        self.checker = None
        if self.options["compare"] == "validator":
            ns: dict = {}
            source = (path / "checker.py").read_text(encoding="utf-8")
            exec(compile(source, str(path / "checker.py"), "exec"), ns)
            self.checker = ns["check"]

    def case(self, raw, where: str) -> dict:
        return normalize_case(raw, where, self if self.is_design else None)

    def inputs(self, case: dict) -> list:
        """What run_reference and brute take: the arguments, or [the calls] for a design."""
        return [case["ops"]] if self.is_design else case["args"]

    def run_ops(self, cls, ops: list, module) -> tuple[list, float]:
        """Make the calls on a new `cls`: (each call's result, None for the constructor; ms the
        method calls took, which a design's limit_ms covers)."""
        kinds, results = self.design.get("methods", {}), self.design.get("results", {})

        def adapt(name, args):
            ks = kinds.get(name, [])
            return [
                runner.adapt_arg(ks[i] if i < len(ks) else None, a, module)
                for i, a in enumerate(copy.deepcopy(args))
            ]

        def go():
            obj = cls(*adapt("__init__", ops[0][1:]))
            out, spent = [None], 0.0
            for name, *args in ops[1:]:
                adapted = adapt(name, args)
                started = time.perf_counter()
                result = getattr(obj, name)(*adapted)
                spent += (time.perf_counter() - started) * 1000
                out.append(runner.plain(runner.adapt_result(results.get(name), result)))
            return out, spent

        out, spent = runner.call(go, [], deep=True)
        return jsonable(out), spent

    def run_reference(self, args: list):
        if self.is_design:
            return self.run_ops(getattr(self.reference, self.class_name), args[0], self.reference)
        kinds = self.arg_kinds
        adapted = [
            runner.adapt_arg(kinds[i] if i < len(kinds) else None, a, self.reference)
            for i, a in enumerate(copy.deepcopy(args))
        ]
        method = getattr(self.reference.Solution(), self.method)
        timing: dict = {}
        result = runner.call(method, adapted, deep=True, timing=timing)
        ms = timing["ms"]
        if self.adapters.get("check") == "arg0":
            out = runner.adapt_result(kinds[0] if kinds else None, adapted[0])
        else:
            out = runner.adapt_result(self.adapters.get("result"), result)
        return jsonable(runner.plain(out)), ms

    def agree(self, args, expect, actual) -> tuple[bool, str | None]:
        return runner.compare(self.options, copy.deepcopy(args), expect, actual, self.checker)

    def run_brute(self, brute, args: list):
        """brute() on the inputs; for a class design, the calls made on a new Brute."""
        if self.is_design:
            return self.run_ops(brute, args[0], self.cases)[0]
        return jsonable(runner.plain(brute(*copy.deepcopy(args))))


def build(path: Path, write: bool) -> list[str]:
    """Build one problem. Returns warnings; raises BuildError on a problem."""
    warnings: list[str] = []
    prob = Problem(path)
    shown_src = getattr(prob.cases, "SHOWN", None)
    hidden_src = getattr(prob.cases, "HIDDEN", None)
    if not shown_src or not hidden_src:
        raise BuildError("cases.py needs non-empty SHOWN and HIDDEN lists")

    def expand(cases, prefix: str, default_name: str) -> list[dict]:
        out = []
        for i, raw in enumerate(cases, 1):
            case = prob.case(raw, f"{prefix}{i}")
            args = prob.inputs(case)
            got, ms = prob.run_reference(args)
            if "expect" in case:
                ok, why = prob.agree(args, jsonable(case["expect"]), got)
                if not ok:
                    raise BuildError(
                        f"{prefix}{i} ({case.get('name', '')}): the reference returned {got!r} "
                        f"but the case expects {case['expect']!r}" + (f" ({why})" if why else "")
                    )
                expect = jsonable(case["expect"])
            else:
                expect = got
            limit = case.get("limit_ms")
            # One run can be slow because the machine is busy: time it twice more and keep
            # the fastest before warning.
            for _ in range(2):
                if not limit or ms * 10 <= limit:
                    break
                ms = min(ms, prob.run_reference(args)[1])
            if limit and ms * 10 > limit:
                warnings.append(
                    f"{prefix}{i}: the reference took {ms:.0f} ms; keep it under a tenth of "
                    f"limit_ms={limit} so slower machines pass"
                )
            test = {"id": f"{prefix}{i}", "name": case.get("name") or f"{default_name} {i}"}
            key = "ops" if prob.is_design else "args"
            test.update({key: case[key], "expect": expect})
            if limit:
                test["limit_ms"] = limit
            out.append(test)
        return out

    shown = expand(shown_src, "s", "Example")
    if any(t.get("limit_ms") for t in shown):
        raise BuildError("shown tests can't have limit_ms; put large inputs in HIDDEN")
    # Time-limited tests go last: a test that's too slow stops the run, and the rest don't run.
    hidden_src = sorted(hidden_src, key=lambda c: isinstance(c, dict) and "limit_ms" in c)
    hidden = expand(hidden_src, "h", "Hidden")

    brute_name, naive_name = ("Brute", "Naive") if prob.is_design else ("brute", "naive")
    brute = getattr(prob.cases, brute_name, None)
    checked = 0
    if brute is not None:
        rng = random.Random(RANDOM_SEED)
        made = getattr(prob.cases, "random_cases", lambda r: [])(rng)
        random_args = [
            prob.inputs(prob.case(a, "random_cases()")) if prob.is_design else jsonable(list(a))
            for a in made
        ]
        pool = [
            (t["id"], prob.inputs(t), t["expect"]) for t in shown + hidden if not t.get("limit_ms")
        ]
        for n, args in enumerate(random_args, 1):
            pool.append((f"random #{n}", args, prob.run_reference(args)[0]))
        for label, args, ref_out in pool:
            want = prob.run_brute(brute, args)
            ok, why = prob.agree(args, want, ref_out)
            if not ok:
                raise BuildError(
                    f"{label}: reference {ref_out!r} disagrees with brute {want!r} for "
                    f"args {json.dumps(args)[:300]}" + (f" ({why})" if why else "")
                )
            checked += 1
    else:
        warnings.append(f"no {brute_name}: the reference is not cross-checked")

    # Each time-limited test must reject the slow approach: naive() if cases.py has one (the
    # plausible-but-slow solution), otherwise brute(). For a design, the classes Naive and Brute.
    slow_name = naive_name if hasattr(prob.cases, naive_name) else brute_name
    if hasattr(prob.cases, slow_name):
        for t in hidden:
            if t.get("limit_ms"):
                fast = slow_finishes(path, slow_name, prob.inputs(t), t["limit_ms"], prob)
                if fast is not None:
                    warnings.append(
                        f"{t['id']} ({t['name']}): {slow_name}() finishes in {fast:.0f} ms, "
                        f"inside limit_ms={t['limit_ms']}, so the test doesn't reject it. Make "
                        "the input larger or harder"
                        + (
                            ""
                            if slow_name == naive_name
                            else f", or add {naive_name} if {brute_name} is fast"
                        )
                        + "."
                    )

    data = {"shown": shown, "hidden": hidden}
    text = render_tests(data)
    target = path / "tests.json"
    if write:
        target.write_text(text, encoding="utf-8")
    elif not target.exists() or target.read_text(encoding="utf-8") != text:
        raise BuildError("tests.json is out of date: run tools/build_algo.py")

    # The real runner, natively in a subprocess (tests/js/ runs it in the browser's Python).
    problem = algorithms._load(path) if target.exists() else None
    if problem is not None:
        verify_with_runner(problem, warnings)
    check_markdown(path)
    print(
        f"  {path.name}: {len(shown)} shown, {len(hidden)} hidden"
        + (f", {checked} cross-checked against brute()" if brute else "")
    )
    return warnings


SLOW_TIMER = """
import importlib.util, json, sys, threading, time
sys.setrecursionlimit(200_000)
threading.stack_size(64 * 1024 * 1024)
spec = importlib.util.spec_from_file_location("cases", sys.argv[1])
cases = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cases)
args = json.load(open(sys.argv[2], encoding="utf-8"))
def go():
    t = time.perf_counter()
    getattr(cases, sys.argv[3])(*args)
    print((time.perf_counter() - t) * 1000)
worker = threading.Thread(target=go)
worker.start()
worker.join()
"""

# A class design's Naive or Brute: the calls on one instance, timing the method calls only.
# Arguments are built as for the reference (argv[4]: each method's adapter kinds).
SLOW_DESIGN_TIMER = """
import importlib.util, json, sys, threading, time
sys.setrecursionlimit(200_000)
threading.stack_size(64 * 1024 * 1024)
sys.path.insert(0, sys.argv[5])
from engjobkit import runner
spec = importlib.util.spec_from_file_location("cases", sys.argv[1])
cases = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cases)
(ops,) = json.load(open(sys.argv[2], encoding="utf-8"))
kinds = json.loads(sys.argv[4])
def adapt(name, args):
    ks = kinds.get(name, [])
    return [runner.adapt_arg(ks[i] if i < len(ks) else None, a, cases) for i, a in enumerate(args)]
def go():
    obj = getattr(cases, sys.argv[3])(*adapt("__init__", ops[0][1:]))
    spent = 0.0
    for name, *args in ops[1:]:
        adapted = adapt(name, args)
        t = time.perf_counter()
        getattr(obj, name)(*adapted)
        spent += time.perf_counter() - t
    print(spent * 1000)
worker = threading.Thread(target=go)
worker.start()
worker.join()
"""


def slow_finishes(
    path: Path, name: str, args: list, limit_ms: int, prob: Problem | None = None
) -> float | None:
    """The time naive() or brute() takes on a large test, in ms, if it finishes inside the
    limit; else None. Runs in a subprocess so a slow one can be killed."""
    design = prob is not None and prob.is_design
    timer = SLOW_DESIGN_TIMER if design else SLOW_TIMER
    extra = [json.dumps(prob.design.get("methods", {})), str(ROOT)] if design else []
    with tempfile.TemporaryDirectory() as tmp:
        args_file = Path(tmp) / "args.json"
        args_file.write_text(json.dumps(args), encoding="utf-8")
        try:
            proc = subprocess.run(
                [sys.executable, "-c", timer, str(path / "cases.py"), str(args_file), name, *extra],
                capture_output=True,
                text=True,
                timeout=1 + limit_ms * 3 / 1000,
            )
        except subprocess.TimeoutExpired:
            return None
    if proc.returncode != 0:
        raise BuildError(f"{name} fails on a large test: {proc.stderr[-500:]}")
    ms = float(proc.stdout.strip().splitlines()[-1])
    return ms if ms <= limit_ms else None


def verify_with_runner(problem: algorithms.Problem, warnings: list[str]) -> None:
    tests = algorithms.tests(problem, include_hidden=True)
    options = problem.runner_options()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        run = execution.run_tests(
            work / "ref", algorithms.solution_code(problem), problem.class_name, tests, options
        )
        if run.import_error or run.crashed or run.timed_out or run.stopped:
            why = run.import_error or run.crashed or run.stopped or "timeout"
            raise BuildError(f"the reference fails in the runner: {why}")
        failed = [t["id"] for t in tests if not run.results.get(t["id"], {}).get("passed")]
        if failed:
            first = run.results.get(failed[0], {})
            raise BuildError(
                f"the reference fails {failed} in the runner: {first.get('error')} "
                f"{first.get('steps')}"
            )
        slowest = max((r.get("ms") or 0) for r in run.results.values())
        if slowest > 2000:
            warnings.append(f"the slowest test takes {slowest:.0f} ms in the runner")

        stub = execution.run_tests(
            work / "stub", algorithms.starter_code(problem), problem.class_name, tests, options
        )
        if stub.import_error:
            raise BuildError(f"the starter code doesn't import: {stub.import_error}")
        if all(r.get("passed") for r in stub.results.values()):
            raise BuildError("the starter code passes every test: the tests check nothing")

        scratch = execution.run_scratch(
            work / "scratch",
            algorithms.solution_code(problem),
            algorithms.scratch_starter(problem),
            {"helpers.py": HELPERS_FILE.read_text(encoding="utf-8")},
        )
        if scratch["exit_code"] != 0:
            raise BuildError(f"the scratch starter fails with the reference: {scratch['stderr']}")


def check_markdown(path: Path) -> None:
    for name in ("statement.md", "hints.md", "explanation.md"):
        text = (path / name).read_text(encoding="utf-8")
        if name == "explanation.md":
            if len(algorithms.SOLUTION_MARKER.findall(text)) != 1:
                raise BuildError("explanation.md needs one empty ```solution block")
            solution = (path / "solution.py").read_text(encoding="utf-8")
            text = algorithms.expand_solution(text, solution)
        html = render_markdown(text)
        m = re.search(r'<div class="diagram-error"><strong>([^<]*)</strong>\s*([^<]*)', html)
        if m:
            raise BuildError(f"{name}: {m.group(1)} {m.group(2).strip()}")


def render_tests(data: dict) -> str:
    """One test per line: readable diffs, compact big inputs."""
    parts = ["{"]
    parts.append(f'"_generated": "{GENERATED_NOTE}",')
    for key in ("shown", "hidden"):
        lines = [json.dumps(t, separators=(",", ":")) for t in data[key]]
        parts.append(f'"{key}": [\n' + ",\n".join(lines) + "\n]" + ("," if key == "shown" else ""))
    parts.append("}")
    return "\n".join(parts) + "\n"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("ids", nargs="*", help="problem folders (default: all)")
    parser.add_argument("--check", action="store_true", help="verify only; write nothing")
    args = parser.parse_args(argv)
    keep_full_speed()
    sys.setrecursionlimit(runner.DEEP_RECURSION_LIMIT)
    threading.stack_size(runner.DEEP_STACK_BYTES)
    root = config.ALGO_DIR
    folders = (
        [root / i for i in args.ids]
        if args.ids
        else sorted(p for p in root.iterdir() if p.is_dir() and (p / "problem.json").exists())
    )
    failures = 0
    numbers: dict[int, str] = {}
    for path in folders:
        try:
            for w in build(path, write=not args.check):
                print(f"  warning: {path.name}: {w}")
            number = json.loads((path / "problem.json").read_text(encoding="utf-8"))["number"]
            if number in numbers:
                raise BuildError(f"number {number} is also used by {numbers[number]}")
            numbers[number] = path.name
        except BuildError as exc:
            failures += 1
            print(f"FAILED {path.name}: {exc}")
        except Exception as exc:  # an exception in a reference, brute() or cases.py
            failures += 1
            print(f"FAILED {path.name}: {type(exc).__name__}: {exc}")
    print(f"{len(folders) - failures} of {len(folders)} problems OK")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
