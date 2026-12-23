def check(args, expect, actual):
    """Any peak is right: an index whose value is larger than each neighbor that exists."""
    (nums,) = args
    if isinstance(actual, bool) or not isinstance(actual, int):
        return f"Return an index (an int), not {type(actual).__name__}."
    if not 0 <= actual < len(nums):
        return f"{actual} is not an index of nums (0 to {len(nums) - 1})."
    value = nums[actual]
    if actual > 0 and nums[actual - 1] > value:
        return f"Index {actual} ({value}) isn't a peak: its left neighbor is {nums[actual - 1]}."
    if actual < len(nums) - 1 and nums[actual + 1] > value:
        return f"Index {actual} ({value}) isn't a peak: its right neighbor is {nums[actual + 1]}."
    return True
