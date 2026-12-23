def check(args, expect, actual):
    """Only the first k elements of nums count, where k is the number of distinct values: they
    must be those values, once each, in increasing order. The rest can hold anything."""
    (nums,) = args
    unique = sorted(set(nums))
    k = len(unique)
    if not isinstance(actual, list):
        return "nums should still be a list after the call."
    if len(actual) < k:
        return f"nums has {len(actual)} elements after the call, but k = {k} values must be kept."
    head = actual[:k]
    if head == unique:
        return True
    if k <= 12:
        return (
            f"The first k = {k} elements of nums are {head}; they should be {unique}: each value "
            "once, in increasing order."
        )
    i = next(i for i in range(k) if head[i] != unique[i])
    return (
        f"nums[{i}] is {head[i]}, but the first k = {k} elements should be each value once, in "
        f"increasing order, which puts {unique[i]} there."
    )
