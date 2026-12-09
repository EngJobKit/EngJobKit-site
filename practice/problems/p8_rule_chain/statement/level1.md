Build an engine for named decision rules. A rule's result is `"pass"`, `"fail"`, or the name of another rule, which means "whatever that rule says".

- `add_rule(timestamp, name, result) -> bool` adds a rule. `result` may name a rule that doesn't exist (yet). Returns `False` if a rule called `name` exists, or if `name` is `"pass"` or `"fail"`.
- `set_result(timestamp, name, result) -> bool` replaces a rule's result. Returns `False` for a missing rule.
- `resolve(timestamp, name) -> str | None` follows the rule's chain and returns:
    - `"pass"` or `"fail"` when the chain ends there;
    - `"missing"` when the chain reaches a name that isn't a rule;
    - `"cycle"` when the chain comes back to a rule it has already been through.

    Returns `None` if `name` itself isn't a rule.
