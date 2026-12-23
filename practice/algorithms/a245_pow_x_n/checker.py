def check(args, expect, actual):
    """x^n is a float, and correct methods round differently (repeated squaring loses a little
    precision for large n), so accept any answer within a relative error of 1e-5 of the
    reference's. A relative check, not an absolute one, so that 0 is no answer for 1e-10. Values
    below 1e-300, where a double runs out of precision, count as 0."""
    if isinstance(actual, bool) or not isinstance(actual, (int, float)):
        return f"Return a number, not {type(actual).__name__}."
    if not abs(actual - expect) <= 1e-5 * max(abs(expect), 1e-300):
        return f"Expected {expect!r} (within a relative 1e-5), got {actual!r}."
    return True
