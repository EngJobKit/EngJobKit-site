"""Mutant: an any group passes when one member passes, even if another is broken."""

from __future__ import annotations

from bisect import bisect_right
from collections.abc import Callable
from dataclasses import dataclass

# Design in brief
# ---------------
# - Every rule has one shape: a mode and the names it refers to. "Follow rule X" is an "all" of
#   one member, so plain and combined rules share one traversal.
# - Resolving is a depth-first search that keeps two things apart: `path` (names being resolved
#   right now, so meeting one again is a loop) and `done` (finished names, whose answer is reused).
# - Rules are never edited in place. Each change appends a new version with its timestamp, so
#   resolving in the past is the same search with a different lookup.

FINAL = ("pass", "fail")


@dataclass(frozen=True)
class Rule:
    mode: str  # "pass" or "fail" when refs is empty, else "all" or "any"
    refs: tuple[str, ...] = ()


Lookup = Callable[[str], Rule | None]


def _plain(result: str) -> Rule:
    return Rule(result) if result in FINAL else Rule("all", (result,))


def _outcome(name: str, lookup: Lookup, done: dict[str, str], path: set[str]) -> str:
    if name in done:
        return done[name]
    if name in path:  # we came back to a rule we are still inside: a loop
        return "cycle"
    rule = lookup(name)
    if rule is None:
        return "missing"
    if not rule.refs:
        return rule.mode
    path.add(name)
    # Evaluate every member (a list, not a lazy any/all): a broken one must not be skipped.
    results = [_outcome(ref, lookup, done, path) for ref in rule.refs]
    path.remove(name)  # leaving: reaching this name by another route is not a loop
    if rule.mode == "any" and "pass" in results:
        outcome = "pass"
    elif "cycle" in results:
        outcome = "cycle"
    elif "missing" in results:
        outcome = "missing"
    else:
        combine = all if rule.mode == "all" else any
        outcome = "pass" if combine(r == "pass" for r in results) else "fail"
    done[name] = outcome
    return outcome


class RuleEngine:
    def __init__(self) -> None:
        self.rules: dict[str, Rule] = {}  # the rules as they are now
        self.history: dict[str, list[tuple[int, Rule | None]]] = {}  # None marks a deletion

    # -- helpers ------------------------------------------------------------------------
    def _store(self, timestamp: int, name: str, rule: Rule | None) -> None:
        # The only place that writes, so the current rules and the history always agree.
        if rule is None:
            del self.rules[name]
        else:
            self.rules[name] = rule
        self.history.setdefault(name, []).append((timestamp, rule))

    def _reachable(self, start: str) -> set[str]:
        """Every name that `start` refers to, directly or through other rules."""
        seen: set[str] = set()
        stack = list(self.rules[start].refs)
        while stack:
            name = stack.pop()
            if name not in seen:
                seen.add(name)
                if name in self.rules:
                    stack.extend(self.rules[name].refs)
        return seen

    # -- Level 1 ------------------------------------------------------------------------
    def add_rule(self, timestamp: int, name: str, result: str) -> bool:
        """Add a rule; return False if the name is taken or is "pass" or "fail"."""
        if name in self.rules or name in FINAL:
            return False
        self._store(timestamp, name, _plain(result))
        return True

    def set_result(self, timestamp: int, name: str, result: str) -> bool:
        """Replace a rule's result; return False for a missing rule."""
        if name not in self.rules:
            return False
        self._store(timestamp, name, _plain(result))
        return True

    def resolve(self, timestamp: int, name: str) -> str | None:
        """Return "pass", "fail", "missing" or "cycle"; None if name isn't a rule."""
        if name not in self.rules:
            return None
        return _outcome(name, self.rules.get, {}, set())

    # -- Level 2 ------------------------------------------------------------------------
    def delete_rule(self, timestamp: int, name: str) -> bool:
        """Remove a rule; return False for a missing rule."""
        if name not in self.rules:
            return False
        self._store(timestamp, name, None)
        return True

    def is_valid(self, timestamp: int) -> bool:
        """Return True if every rule refers only to existing rules."""
        return all(ref in self.rules for rule in self.rules.values() for ref in rule.refs)

    def is_eligible(self, timestamp: int) -> bool:
        """Return True if every rule resolves to "pass"."""
        # One `done` shared by every starting rule: each rule is worked out once. Starting from
        # every rule also covers groups of rules that aren't connected to each other.
        done: dict[str, str] = {}
        return all(_outcome(name, self.rules.get, done, set()) == "pass" for name in self.rules)

    def loop_rules(self, timestamp: int) -> str:
        """Return the names of rules that are part of a loop, sorted, joined with ", "."""
        # On a loop means "can reach itself". Rules that only lead into a loop can't.
        return ", ".join(sorted(n for n in self.rules if n in self._reachable(n)))

    # -- Level 3 ------------------------------------------------------------------------
    def add_group(self, timestamp: int, name: str, mode: str, members: list[str]) -> bool:
        """Add an "all" or "any" rule over members; return False for invalid input."""
        if name in self.rules or name in FINAL or mode not in ("all", "any"):
            return False
        if not members or any(member in FINAL for member in members):
            return False
        self._store(timestamp, name, Rule(mode, tuple(members)))
        return True

    # -- Level 4 ------------------------------------------------------------------------
    def dependents(self, timestamp: int, name: str) -> str:
        """Return the other rules that depend on name, sorted, joined with ", "."""
        found = (n for n in self.rules if n != name and name in self._reachable(n))
        return ", ".join(sorted(found))

    def resolve_at(self, timestamp: int, name: str, at: int) -> str | None:
        """Return what resolve gave for name at time `at`; None if it wasn't a rule then."""

        def lookup(wanted: str) -> Rule | None:
            versions = self.history.get(wanted, [])
            # bisect_right so that a change made exactly at `at` is included.
            index = bisect_right(versions, at, key=lambda version: version[0])
            return versions[index - 1][1] if index else None

        if lookup(name) is None:
            return None
        return _outcome(name, lookup, {}, set())
