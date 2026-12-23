import heapq


class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        # Walk the indices from the largest nums2 to the smallest. At each step the current nums2
        # value is the smallest seen so far, so it can serve as the minimum of any set chosen
        # from the indices seen so far, and the best such set takes their k largest nums1 values.
        # Pairs (nums2, nums1) keep each index's two values together; largest nums2 first.
        pairs = sorted(zip(nums2, nums1, strict=True), reverse=True)

        # A min-heap of the k largest nums1 values seen so far, and their sum. The root is the
        # smallest of them: the one to drop when a new value arrives and the heap is too big.
        chosen: list[int] = []
        total = 0
        best = 0

        for minimum, value in pairs:
            heapq.heappush(chosen, value)
            total += value
            if len(chosen) > k:
                total -= heapq.heappop(chosen)  # keep only the k largest
            if len(chosen) == k:
                # Every chosen index has nums2 >= minimum, so this is at most the real score of
                # the chosen set (exactly it, unless the new value was popped straight away).
                best = max(best, total * minimum)

        return best  # Python ints don't overflow; Java and C++ need 64 bits here
