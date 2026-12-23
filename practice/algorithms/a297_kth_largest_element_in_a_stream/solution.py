import heapq


class KthLargest:
    def __init__(self, k: int, nums: list[int]) -> None:
        # A min-heap holding the k largest values seen so far. The smallest of them, heap[0],
        # is the k-th largest of everything. Values below it can never matter again: a later
        # value only pushes the k-th largest up, never down.
        self.k = k
        self.heap: list[int] = []
        for x in nums:  # the starting values go through the same door as later ones
            self.add(x)

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            # Fewer than k values so far: every value belongs.
            heapq.heappush(self.heap, val)
        elif val > self.heap[0]:
            # val joins the k largest, and the smallest of them drops out: one O(log k) step.
            heapq.heapreplace(self.heap, val)
        # Otherwise val is too small to be among the k largest, and nothing changes.
        return self.heap[0]
