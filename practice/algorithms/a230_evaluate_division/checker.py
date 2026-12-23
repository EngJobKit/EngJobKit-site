def check(args, expect, actual):
    """The answers are floats, reached by multiplying along different paths in different
    solutions, so compare each with a tolerance: 1e-5, relative for answers above 1."""
    _equations, _values, queries = args
    if not isinstance(actual, list) or len(actual) != len(queries):
        return f"Return a list with one answer per query ({len(queries)} queries)."
    for i, (want, got) in enumerate(zip(expect, actual, strict=True)):
        c, d = queries[i]
        if isinstance(got, bool) or not isinstance(got, int | float):
            return f"Answer {i} ({c} / {d}) is not a number."
        # Written as "not <=" so that NaN, which compares false with everything, fails.
        if not abs(got - want) <= 1e-5 * max(1.0, abs(want)):
            return f"Query {i}, {c} / {d}: expected {want:.6g}, got {got:.6g}."
    return True
