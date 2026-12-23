import heapq
from collections import Counter, deque


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        # Only how many tasks each label has matters. Labels with equal counts are
        # interchangeable, so the heap holds just the counts, negated because heapq is a
        # min-heap: heap[0] is minus the largest count among the labels ready to run.
        ready = [-count for count in Counter(tasks).values()]
        heapq.heapify(ready)

        # Labels cooling down, as (time they can run again, negated count left). Every cooldown
        # has the same length, so they become ready in the order they were added: a FIFO queue.
        cooling: deque[tuple[int, int]] = deque()

        time = 0
        while ready or cooling:
            # Labels whose cooldown has ended compete with the ready ones again.
            while cooling and cooling[0][0] <= time:
                heapq.heappush(ready, cooling.popleft()[1])

            if ready:
                # Greedy: run the ready label with the most tasks left; it is the one that can
                # force idle time later.
                left = heapq.heappop(ready) + 1  # one task done (counts are negative)
                if left < 0:  # tasks remain: it may run again n units later, at time + n + 1
                    cooling.append((time + n + 1, left))
                time += 1
            else:
                # Nothing can run: idle until the first cooling label is ready, in one jump.
                # Stepping through idle units one at a time would cost O(len(tasks) * n).
                time = cooling[0][0]

        return time
