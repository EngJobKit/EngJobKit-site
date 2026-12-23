import heapq


class SmallestInfiniteSet:
    def __init__(self) -> None:
        # The set is endless, but only finitely many numbers ever leave it. So hold it as two
        # parts: every integer from self.next upward (one number stands for all of them)...
        self.next = 1
        # ...and the numbers below self.next that were popped and then added back: a min-heap
        # to find the smallest, and a set so that no number goes into the heap twice.
        self.heap: list[int] = []
        self.returned: set[int] = set()

    def popSmallest(self) -> int:
        # Everything in the heap is below self.next, so the heap's smallest wins if it has one.
        if self.heap:
            smallest = heapq.heappop(self.heap)
            self.returned.remove(smallest)
            return smallest
        # Otherwise the smallest is the start of the endless part, which moves up by one.
        self.next += 1
        return self.next - 1

    def addBack(self, num: int) -> None:
        # A number at or above self.next was never popped, and a number in self.returned is
        # already back: either way it's in the set, and nothing changes.
        if num < self.next and num not in self.returned:
            self.returned.add(num)
            heapq.heappush(self.heap, num)
