import heapq


class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        # heapq is a min-heap, so store each weight negated: heap[0] is minus the heaviest stone.
        heap = [-weight for weight in stones]
        heapq.heapify(heap)  # O(n), cheaper than n separate pushes

        # One iteration is one turn: smash the two heaviest stones.
        while len(heap) > 1:
            y = -heapq.heappop(heap)  # the heaviest stone
            x = -heapq.heappop(heap)  # the next heaviest, so x <= y
            if y > x:
                # The lighter stone is destroyed and the heavier one goes back, y - x lighter.
                # Negate it on the way in, like every weight in the heap.
                heapq.heappush(heap, -(y - x))
            # When y == x both stones are destroyed: push nothing.

        # The last pair may have destroyed each other, leaving no stone at all.
        return -heap[0] if heap else 0
