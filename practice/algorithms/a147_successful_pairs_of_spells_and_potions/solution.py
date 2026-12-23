from bisect import bisect_left


class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        # Sort the potions once. For a spell of strength s, a potion p works exactly when
        # p >= success / s, so the potions that work are a suffix of the sorted list.
        ordered = sorted(potions)  # a copy: the caller's list stays as it was
        m = len(ordered)
        result = []
        for s in spells:
            # The weakest potion that works: success / s rounded up, in exact integer arithmetic.
            # (success + s - 1) // s pushes any remainder up to the next whole number.
            need = (success + s - 1) // s
            # bisect_left is the "first index whose value is >= need" binary search, so a potion
            # exactly at the threshold is counted. Everything from there to the end works.
            first = bisect_left(ordered, need)
            result.append(m - first)
        return result
