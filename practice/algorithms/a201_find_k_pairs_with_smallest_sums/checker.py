from collections import Counter


def check(args, expect, actual):
    """Pairs with equal sums can be swapped at the cut, so accept any k pairs that (1) can be made
    from distinct positions of nums1 and nums2 and (2) have the same multiset of sums as the
    reference's k pairs, which are the k smallest sums."""
    nums1, nums2, k = args
    if not isinstance(actual, list):
        return f"Return a list of pairs, not {type(actual).__name__}."
    if len(actual) != len(expect):
        return f"Return k = {k} pairs; got {len(actual)}."
    for pair in actual:
        if (
            not isinstance(pair, list)
            or len(pair) != 2
            or not all(isinstance(x, int) and not isinstance(x, bool) for x in pair)
        ):
            return f"Each pair must be a list of two integers [u, v]; got {pair!r}."

    # Each value pair [u, v] can be made (count of u in nums1) * (count of v in nums2) times.
    count1, count2 = Counter(nums1), Counter(nums2)
    for (u, v), used in Counter(tuple(pair) for pair in actual).items():
        available = count1[u] * count2[v]
        if available == 0:
            return f"[{u}, {v}] is not a pair: {u} must come from nums1 and {v} from nums2."
        if used > available:
            return (
                f"[{u}, {v}] appears {used} times, but nums1 and nums2 can only make it "
                f"{available} time{'s' if available != 1 else ''}."
            )

    mine = sorted(u + v for u, v in actual)
    best = sorted(u + v for u, v in expect)
    for position, (got, want) in enumerate(zip(mine, best, strict=True)):
        if got != want:
            return (
                f"Your pairs' sums, sorted, are not the {k} smallest: sum number {position + 1} "
                f"is {got}, but it should be {want}."
            )
    return True
