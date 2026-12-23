def check(args, expect, actual):
    """The median is a float, so accept any answer within 1e-5 of the reference's (absolute, or
    relative for large values)."""
    if isinstance(actual, bool) or not isinstance(actual, (int, float)):
        return f"Return a number, not {type(actual).__name__}."
    if abs(actual - expect) > 1e-5 * max(1.0, abs(expect)):
        return f"Expected {expect}, got {actual}."
    return True
