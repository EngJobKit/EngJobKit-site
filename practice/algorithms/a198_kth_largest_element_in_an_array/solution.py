import random


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # Sorted ascending, the k-th largest value sits at index n - k. Quickselect finds the value
        # that belongs at that index without sorting the rest.
        a = list(nums)  # partition a copy, so the caller's list keeps its order
        target = len(a) - k
        lo, hi = 0, len(a) - 1  # the value for index target is somewhere in a[lo..hi]

        while True:
            # A random pivot: a fixed choice (say a[hi]) makes sorted input split as badly as
            # possible every time, which is O(n²).
            pivot = a[random.randint(lo, hi)]

            # Three-way partition of a[lo..hi] (the Dutch national flag):
            #   a[lo..lt-1] < pivot      a[lt..i-1] == pivot
            #   a[i..gt] not yet seen    a[gt+1..hi] > pivot
            # Keeping the equal values together means an array full of one value is done in a
            # single pass, instead of one pass per value.
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if a[i] < pivot:
                    a[lt], a[i] = a[i], a[lt]
                    lt += 1
                    i += 1
                elif a[i] > pivot:
                    a[i], a[gt] = a[gt], a[i]
                    gt -= 1  # don't advance i: the value swapped in hasn't been looked at yet
                else:
                    i += 1

            # Every value has moved to the side of its sorted position, so the target index tells
            # us which side to keep. Only one side is followed, so this is a loop, not recursion.
            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                return pivot  # the target index is inside the block of values equal to the pivot
