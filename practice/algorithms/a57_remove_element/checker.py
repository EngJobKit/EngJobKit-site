from collections import Counter


def check(args, expect, actual):
    """Only the first k elements of nums count, in any order, where k is the number of elements
    that aren't val. The rest of the array can hold anything."""
    nums, val = args
    kept = [x for x in nums if x != val]
    k = len(kept)
    if not isinstance(actual, list):
        return "nums should still be a list after the call."
    if len(actual) < k:
        return f"nums has {len(actual)} elements after the call, but k = {k} values must be kept."
    head = actual[:k]
    got, want = Counter(head), Counter(kept)
    if got == want:
        return True
    if k <= 12:
        return (
            f"The first k = {k} elements of nums are {head}; they should be {kept}, in any order."
        )
    for x in sorted(set(got) | set(want)):
        if got[x] != want[x]:
            return (
                f"The first k = {k} elements of nums should be the elements that aren't {val}, in "
                f"any order, but {x} appears {got[x]} times there instead of {want[x]}."
            )
    return False
