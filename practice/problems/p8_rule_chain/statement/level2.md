- `delete_rule(timestamp, name) -> bool` removes a rule. Rules that refer to it keep referring to it. Returns `False` for a missing rule.
- `is_valid(timestamp) -> bool` returns `True` if every rule's result is `"pass"`, `"fail"` or the name of an existing rule. A loop doesn't make the rules invalid.
- `is_eligible(timestamp) -> bool` returns `True` if every rule resolves to `"pass"`.
- `loop_rules(timestamp) -> str` returns the names of the rules that are part of a loop: following results from such a rule leads back to itself. A rule that only leads into a loop is not part of it. Names are sorted ascending and joined with `", "`. Returns `""` if there are none.

With no rules at all, `is_valid` and `is_eligible` return `True`.
