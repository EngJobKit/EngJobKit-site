from collections import defaultdict


class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        # targets[a] lists the destinations of the unused tickets out of airport a. Sorting in
        # reverse puts the alphabetically smallest destination at the end of each list, so
        # pop() takes it in O(1). Repeated tickets stay as repeated entries.
        targets: defaultdict[str, list[str]] = defaultdict(list)
        for src, dst in sorted(tickets, reverse=True):
            targets[src].append(dst)

        route: list[str] = []

        def visit(airport: str) -> None:
            # Keep leaving by the smallest unused ticket. Each call returns only when its walk
            # is stuck, so by the time this loop ends, every ticket out of `airport` is used.
            while targets[airport]:
                visit(targets[airport].pop())
            # Nothing left to fly from here: in the trip, this airport comes after everything
            # still to be added. Appending in post-order builds the route from the end.
            route.append(airport)

        visit("JFK")
        return route[::-1]  # the route was built backwards
