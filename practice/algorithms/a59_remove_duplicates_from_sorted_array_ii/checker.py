from collections import Counter


def check(args, expect, actual):
    """Only the first k elements of nums count: each value at most twice, in increasing order,
    where k is the length of that list. The rest can hold anything."""
    (nums,) = args
    counts = Counter(nums)
    want = [x for x in sorted(counts) for _ in range(min(counts[x], 2))]
    k = len(want)
    if not isinstance(actual, list):
        return "nums should still be a list after the call."
    if len(actual) < k:
        return f"nums has {len(actual)} elements after the call, but k = {k} values must be kept."
    head = actual[:k]
    if head == want:
        return True
    if k <= 12:
        return (
            f"The first k = {k} elements of nums are {head}; they should be {want}: each value "
            "at most twice, in increasing order."
        )
    i = next(i for i in range(k) if head[i] != want[i])
    return (
        f"nums[{i}] is {head[i]}, but the first k = {k} elements should be each value at most "
        f"twice, in increasing order, which puts {want[i]} there."
    )
