class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        # Step 1: one pass gives every value's count. (collections.Counter(arr) does the same.)
        counts: dict[int, int] = {}
        for x in arr:
            counts[x] = counts.get(x, 0) + 1

        # Step 2: Contains Duplicate on the counts. Loop over the dict's values, one count per
        # distinct value, not over arr, which would see each value's count many times.
        seen_counts: set[int] = set()
        for c in counts.values():
            if c in seen_counts:
                return False  # an earlier value occurs exactly as often
            seen_counts.add(c)
        return True
