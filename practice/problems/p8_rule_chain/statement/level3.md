- `add_group(timestamp, name, mode, members) -> bool` adds a rule that combines other rules. `mode` is `"all"` or `"any"`, and `members` is a `list[str]` of rule names, which may not exist yet. Returns `False` if a rule called `name` exists, `name` is `"pass"` or `"fail"`, `mode` is anything else, `members` is empty, or a member is `"pass"` or `"fail"`.

A combined rule is a rule like any other: other rules can refer to it, `delete_rule` removes it, and `set_result` turns it into a plain rule with that result.

It resolves by the first of these that applies:

1. `"cycle"` if it is part of a loop, or a member resolves to `"cycle"`.
2. `"missing"` if a member isn't a rule, or resolves to `"missing"`.
3. Otherwise `"all"` gives `"pass"` only if every member passes, and `"any"` gives `"pass"` if at least one member passes. Else `"fail"`.

So a broken member breaks the rule, even when the other members would already decide it.

Changed behaviour: following a combined rule means stepping to any of its members, so `loop_rules` follows them all, and `is_valid` needs every member to be an existing rule. Two members may depend on the same rule. That is not a loop.
