def check(args, expect, actual):
    """The values inside each list may come in any order, but the lists themselves may not:
    actual[0] must hold nums1's values missing from nums2, and actual[1] the reverse, each value
    once."""
    if (
        not isinstance(actual, list)
        or len(actual) != 2
        or not all(isinstance(p, list) for p in actual)
    ):
        return "Return a list of two lists: [values only in nums1, values only in nums2]."
    names = ("answer[0] (in nums1, not in nums2)", "answer[1] (in nums2, not in nums1)")
    for name, got, want in zip(names, actual, expect, strict=True):
        if not all(isinstance(x, int) and not isinstance(x, bool) for x in got):
            return f"{name} should hold only integers."
        if len(set(got)) != len(got):
            return f"{name} lists a value more than once: {got}."
        missing = sorted(set(want) - set(got))
        extra = sorted(set(got) - set(want))
        problems = []
        if missing:
            problems.append(f"is missing {missing}")
        if extra:
            problems.append(f"should not contain {extra}")
        if problems:
            return f"{name} " + " and ".join(problems) + "."
    return True
