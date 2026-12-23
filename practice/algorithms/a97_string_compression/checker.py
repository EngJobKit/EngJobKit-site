def check(args, expect, actual):
    """The method compresses chars in place, and only its first k entries matter, k being the
    compressed length. So recompute the compressed form from the input and compare it with the
    first k entries of the solver's chars, ignoring whatever follows them."""
    (chars,) = args
    want = []
    i = 0
    while i < len(chars):
        j = i
        while j < len(chars) and chars[j] == chars[i]:
            j += 1
        want.append(chars[i])
        if j - i > 1:
            want.extend(str(j - i))  # one entry per digit
        i = j
    if not isinstance(actual, list):
        return f"chars should still be a list after the call, not {type(actual).__name__}."
    got = actual[: len(want)]
    if got != want:
        return f"The first {len(want)} entries of chars should be {want}, but they are {got}."
    return True
