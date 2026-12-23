class Solution:
    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
        # The k closest elements of a sorted array form a window arr[i : i + k]. Binary search for
        # its start i, which lies between 0 and len(arr) - k.
        lo, hi = 0, len(arr) - k
        while lo < hi:
            mid = (lo + hi) // 2
            # The windows starting at mid and mid + 1 differ only in arr[mid] and arr[mid + k].
            # Compare signed differences, not absolute values: if arr[mid + k] is strictly closer
            # to x, the window starting at mid + 1 is better, so the answer starts after mid.
            # This test is arr[mid] + arr[mid + k] < 2x, which can only go from true to false as
            # mid grows: that is what makes the binary search valid.
            if x - arr[mid] > arr[mid + k] - x:
                lo = mid + 1
            else:
                # arr[mid] is at least as close (and wins a tie as the smaller value): the answer
                # starts at mid or before.
                hi = mid
        return arr[lo : lo + k]  # a slice of a sorted array is already in ascending order
