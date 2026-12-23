import heapq


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        # A max-heap of the k closest points seen so far, keyed on squared distance. heapq is a
        # min-heap, so the distance goes in negated: heap[0] is the FARTHEST of the kept points,
        # the one a closer newcomer pushes out. Squared distance orders points exactly like the
        # real distance, with no square root and no rounding.
        heap: list[tuple[int, int, int]] = []  # (-(x*x + y*y), x, y)

        for x, y in points:
            d = x * x + y * y
            if len(heap) < k:
                heapq.heappush(heap, (-d, x, y))  # still filling up to k points
            elif d < -heap[0][0]:
                # Closer than the farthest kept point: it takes that point's place. heapreplace
                # pops the root and pushes the new entry in one O(log k) step.
                heapq.heapreplace(heap, (-d, x, y))
            # Otherwise k kept points are at least as close: this one can't be in the answer.

        # The heap holds exactly the k closest points; the order doesn't matter.
        return [[x, y] for _, x, y in heap]
