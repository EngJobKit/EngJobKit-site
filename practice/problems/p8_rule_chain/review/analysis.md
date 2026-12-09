The crux is telling a loop apart from a rule that is merely reached twice. Level 1's chains can't show the difference, so a single `seen` set looks right until Level 3 gives rules several members.

## Approach

Every rule becomes the same shape, `Rule(mode, refs)`. `"pass"` and `"fail"` have no `refs`, and "follow rule X" is an `"all"` of one member. One depth-first search then resolves everything, with two sets of state:

- `path`: the names being resolved right now. Meeting one of them again is a loop.
- `done`: finished names and their outcomes. Meeting one again just reuses the answer.

**Data model.** `rules: dict[name, Rule]` for the current set, and `history: dict[name, list[(ts, Rule | None)]]` for every version, with `None` marking a deletion.

## How the crux is handled

- A name is added to `path` on the way down and removed on the way back up, so a diamond (`top -> left -> base` and `top -> right -> base`) is not a loop.
- Outcomes are ranked `cycle`, then `missing`, then pass or fail. All members are evaluated before deciding, so an `"any"` group can't skip past a broken member.
- `loop_rules` asks a different question from `resolve`: can this rule reach itself? A tail that leads into a loop resolves to `"cycle"` but is not on it.
- `resolve_at` runs the same search with a lookup that binary-searches each name's versions, so past and present can't drift apart.

## Complexity

`resolve` and `is_eligible` are O(V + E) with memoization. Without it, groups that share members can take exponential time. `loop_rules` and `dependents` here are O(V·(V + E)), one search per rule, which is the simplest thing to write correctly. Tarjan's strongly connected components finds loop members in O(V + E), and a reverse-edge map answers `dependents` in one search.

## Common mistakes

- Using one `visited` set for both jobs, which reports shared dependencies as loops.
- Reporting every rule that leads into a loop as part of it.
- Short-circuiting `"any"` or `"all"` and missing a broken member.
- Caching outcomes across calls and not clearing them when a rule changes.
- Keeping history only for rules that still exist, so deletions vanish from the past.

## Key snippet

```python
def _outcome(name, lookup, done, path):
    if name in done:
        return done[name]
    if name in path:
        return "cycle"
    rule = lookup(name)
    if rule is None:
        return "missing"
    if not rule.refs:
        return rule.mode
    path.add(name)
    results = [_outcome(ref, lookup, done, path) for ref in rule.refs]
    path.remove(name)  # leaving: another route to this name is not a loop
    ...
```

Remember: "on the current path" means a loop, "already finished" means reuse the answer.
