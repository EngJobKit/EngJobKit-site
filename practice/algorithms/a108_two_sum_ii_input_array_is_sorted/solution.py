class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        # numbers is sorted, so the smallest and largest candidates sit at the two ends. Comparing
        # their sum with target rules one of them out of every pair, for good.
        lo, hi = 0, len(numbers) - 1
        while lo < hi:  # lo < hi: an element can't be paired with itself
            total = numbers[lo] + numbers[hi]
            if total == target:
                return [lo + 1, hi + 1]  # the problem counts positions from 1
            if total < target:
                # Too small even with the largest partner left, numbers[hi]: every other partner is
                # smaller still, so numbers[lo] is in no pair.
                lo += 1
            else:
                # Too big even with the smallest partner left: numbers[hi] is in no pair.
                hi -= 1
        return []  # not reached: every input has exactly one answer
