def check(args, expect, actual):
    """Several alphabets can fit one word list, so accept any string that holds every letter of
    words exactly once and keeps every fact the neighbouring pairs of words give. "" is right
    exactly when the reference found no alphabet (a cycle of facts, or a word followed by its own
    proper prefix)."""
    (words,) = args
    if not isinstance(actual, str):
        return f"Return a string, not {type(actual).__name__}."
    if actual == "":
        if expect == "":
            return True
        return f'An alphabet exists, for example {expect!r}: return one instead of "".'
    none = ' No alphabet sorts these words, so the answer is "".' if expect == "" else ""

    letters = {ch for word in words for ch in word}
    pos = {}
    for ch in actual:
        if ch not in letters:
            return f"{ch!r} isn't in any word." + none
        if ch in pos:
            return f"{ch!r} appears twice in {actual!r}." + none
        pos[ch] = len(pos)
    left = "".join(sorted(letters - set(pos)))
    if left:
        return (
            f"{actual!r} leaves out {left!r}: every letter of words belongs in the answer." + none
        )

    for i in range(len(words) - 1):
        first, second = words[i], words[i + 1]
        for a, b in zip(first, second, strict=False):
            if a != b:
                if pos[a] > pos[b]:
                    return (
                        f"words[{i}] = {first!r} comes before words[{i + 1}] = {second!r}, so "
                        f"{a!r} must come before {b!r}, but {actual!r} puts it after." + none
                    )
                break
        else:
            if len(first) > len(second):
                return (
                    f"words[{i}] = {first!r} is followed by its own prefix {second!r}, which no "
                    'alphabet allows: return "".'
                )
    if expect == "":
        return 'No alphabet sorts these words: return "".'
    return True
