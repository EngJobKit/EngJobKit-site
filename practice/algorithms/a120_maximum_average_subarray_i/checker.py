def check(args, expect, actual):
    """The answer is a float, so accept any number within 1e-5 of the reference's average."""
    if isinstance(actual, bool) or not isinstance(actual, (int, float)):
        return f"Return a number, not {type(actual).__name__}."
    if not abs(actual - expect) <= 1e-5:  # written this way so that NaN fails too
        return f"{actual} is not the largest average of a window of length k: expected {expect}."
    return True
