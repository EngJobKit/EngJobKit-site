import math


def check(args, expect, actual):
    """Averages are floats, so accept each one within 1e-5 of the exact value (relative to the
    value when it is larger than 1)."""
    if not isinstance(actual, list):
        return f"Return a list of numbers, not {type(actual).__name__}."
    if len(actual) != len(expect):
        return f"The tree has {len(expect)} levels, but the answer has {len(actual)} averages."
    for i, (want, got) in enumerate(zip(expect, actual, strict=True)):
        if isinstance(got, bool) or not isinstance(got, (int, float)) or math.isnan(got):
            return f"Level {i}: {got!r} is not a number."
        if abs(got - want) > 1e-5 * max(1.0, abs(want)):
            return f"Level {i}: the average is {want}, but the answer has {got}."
    return True
