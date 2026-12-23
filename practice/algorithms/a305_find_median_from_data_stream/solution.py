import heapq


class MedianFinder:
    def __init__(self) -> None:
        # The numbers split into two halves, each a heap whose top is the number next to the
        # middle. heapq only makes min-heaps, so the smaller half stores its numbers negated:
        # then low[0] is minus the LARGEST number of the smaller half.
        self.low: list[int] = []
        # The larger half, as an ordinary min-heap: high[0] is its SMALLEST number.
        self.high: list[int] = []
        # Two rules hold between calls:
        #   order: every number in low <= every number in high
        #   size:  len(low) == len(high) or len(low) == len(high) + 1
        # so the median is low's top, or the average of the two tops.

    def addNum(self, num: int) -> None:
        # Push num into low, then hand low's largest number to high. Whichever half num
        # belongs in, the number that moves is the right one: if num is small it stays in low
        # and low's old top moves; if num is large it moves straight on to high. The order
        # rule holds again, and high is one number larger.
        heapq.heappush(self.low, -num)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        # The size rule allows low one extra number, never high. Moving high's smallest back
        # keeps the order rule too.
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def findMedian(self) -> float:
        if len(self.low) > len(self.high):
            return float(-self.low[0])  # an odd count: low's top is the middle number
        # An even count: the middle two are the largest of low and the smallest of high.
        return (-self.low[0] + self.high[0]) / 2
