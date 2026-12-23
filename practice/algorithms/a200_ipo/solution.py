import heapq


class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        # Sorted by capital requirement, the affordable projects are always a prefix, and the
        # prefix only grows because capital never goes down. So one pointer, moving forward,
        # finds each project the moment it becomes affordable.
        # Pairs keep each profit with its own requirement; tuples sort by the first field.
        projects = sorted(zip(capital, profits, strict=True))
        unlocked = 0  # projects[:unlocked] have been pushed onto the heap

        # A max-heap (negated profits, since heapq is a min-heap) of the projects we can afford
        # and haven't done yet.
        affordable: list[int] = []

        for _ in range(k):
            # Every project finished so far may have unlocked more: push their profits.
            while unlocked < len(projects) and projects[unlocked][0] <= w:
                heapq.heappush(affordable, -projects[unlocked][1])
                unlocked += 1

            if not affordable:
                # Nothing affordable now means nothing ever: capital only grows by doing projects.
                break

            # Greedy: the most profitable affordable project. A smaller one first can't help: it
            # stays affordable, and the bigger profit unlocks at least as much.
            w += -heapq.heappop(affordable)

        return w
