def check(args, expect, actual):
    """Several answers can be right ("xy(z)" or "x(yz)"), so accept any valid string that keeps
    the characters of s in order and is as long as the reference's answer (then it removed as
    few characters as possible, and only parentheses)."""
    (s,) = args

    def show(text):
        return repr(text) if len(text) <= 60 else repr(text[:57]) + "..."

    if not isinstance(actual, str):
        return f"Return a string, not {type(actual).__name__}."
    rest = iter(s)
    if not all(c in rest for c in actual):
        return (
            f"{show(actual)} can't be made from s by removing characters: keep the rest in order."
        )
    balance = 0
    for i, c in enumerate(actual):
        if c == "(":
            balance += 1
        elif c == ")":
            balance -= 1
            if balance < 0:
                return f"{show(actual)} is not valid: the ')' at index {i} closes nothing."
    if balance:
        return f"{show(actual)} is not valid: {balance} '(' left open."
    if len(actual) < len(expect):
        return (
            f"{show(actual)} removes {len(s) - len(actual)} characters, but removing "
            f"{len(s) - len(expect)} is enough, as in {show(expect)}."
        )
    return len(actual) == len(expect)
