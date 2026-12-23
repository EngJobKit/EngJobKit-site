class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # Binary search the shorter array, a. Then any count i taken from a leaves a count
        # j = half - i for b that is between 0 and len(b).
        a, b = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
        m, n = len(a), len(b)
        # The lower half holds `half` values: the first i of a and the first j = half - i of b.
        # It gets the extra value when m + n is odd.
        half = (m + n + 1) // 2

        # i is "too few" when b's largest lower value is above a's smallest upper value:
        # b[j - 1] > a[i]. Growing i only makes a[i] bigger and b[j - 1] smaller, so the test
        # reads yes, ..., yes, no, ..., no. Find the first no, the usual boundary search.
        lo, hi = 0, m  # i = m is never too few, so the answer is in [lo, hi]
        while lo < hi:
            i = (lo + hi) // 2  # i < m here, so a[i] exists
            j = half - i  # and j >= 1, because half >= m, so b[j - 1] exists
            if b[j - 1] > a[i]:
                lo = i + 1  # too few from a: take more
            else:
                hi = i  # not too few: the answer is i or smaller
        i = lo
        j = half - i
        # The first i that isn't too few isn't too many either (i - 1 was too few, which says
        # b[j] > a[i - 1]), so this split is right. Read the four values around it; a missing one
        # is minus or plus infinity.
        inf = float("inf")
        left_max = max(a[i - 1] if i > 0 else -inf, b[j - 1] if j > 0 else -inf)
        if (m + n) % 2 == 1:
            return float(left_max)  # odd count: the lower half's largest value is the middle
        right_min = min(a[i] if i < m else inf, b[j] if j < n else inf)
        return (left_max + right_min) / 2  # even: the average of the two middle values
