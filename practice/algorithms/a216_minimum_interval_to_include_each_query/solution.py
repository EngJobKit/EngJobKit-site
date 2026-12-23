import heapq


class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        # Answer the queries from smallest to largest, so that an interval, once it has
        # started, stays started for every later query. Each query keeps its position j, so
        # its answer can go back in the right place.
        by_left = sorted(intervals)
        answers = [-1] * len(queries)
        # The intervals that start at or before the current query, smallest first, as
        # (size, right). Some may have ended already; they're removed when they reach the top.
        started: list[tuple[int, int]] = []
        i = 0  # by_left[:i] have been pushed
        for q, j in sorted((q, j) for j, q in enumerate(queries)):
            # Push every interval that has started by q. Each interval is pushed once in all.
            while i < len(by_left) and by_left[i][0] <= q:
                left, right = by_left[i]
                heapq.heappush(started, (right - left + 1, right))
                i += 1
            # The smallest started interval may have ended before q. If so, it has also ended
            # before every later query, so throw it away for good. Ended intervals that aren't
            # on top can wait: they only matter once they reach the top.
            while started and started[0][1] < q:
                heapq.heappop(started)
            if started:
                answers[j] = started[0][0]  # started by q, not ended before q, and the smallest
        return answers
