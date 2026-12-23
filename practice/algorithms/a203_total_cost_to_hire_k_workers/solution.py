import heapq


class Solution:
    def totalCost(self, costs: list[int], k: int, candidates: int) -> int:
        # Two min-heaps hold the costs of the workers the rules look at: the front window and the
        # back window. left and right are the next unseen workers from each end; the workers
        # between them are in neither heap.
        front: list[int] = []
        back: list[int] = []
        left, right = 0, len(costs) - 1
        total = 0

        for _ in range(k):
            # Top up both windows to `candidates` workers. Only while left <= right: once the
            # pointers cross, every remaining worker is already in a heap, so the windows overlap
            # without anyone being counted twice.
            while len(front) < candidates and left <= right:
                heapq.heappush(front, costs[left])
                left += 1
            while len(back) < candidates and left <= right:
                heapq.heappush(back, costs[right])
                right -= 1

            # Hire the cheaper root. A tie goes to the front: every front worker has a smaller
            # index than every back worker. One heap can be empty near the end.
            if back and (not front or back[0] < front[0]):
                total += heapq.heappop(back)
            else:
                total += heapq.heappop(front)

        return total  # Python ints don't overflow; Java and C++ need 64 bits here
