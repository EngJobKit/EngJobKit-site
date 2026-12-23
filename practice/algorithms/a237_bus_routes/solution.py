from collections import defaultdict


class Solution:
    def numBusesToDestination(self, routes: list[list[int]], source: int, target: int) -> int:
        if source == target:
            return 0  # already there: no bus needed, even if no bus stops here

        # The answer counts buses, so search over buses: two buses are neighbours when they
        # share a stop. To find a bus's neighbours, map every stop to the buses that stop there.
        buses_at: defaultdict[int, list[int]] = defaultdict(list)
        for bus, route in enumerate(routes):
            for stop in route:
                buses_at[stop].append(bus)

        # Breadth-first search by levels: `level` holds the buses first reachable with `rides`
        # rides. Level 1 is every bus through the source stop.
        taken = [False] * len(routes)
        level = []
        for bus in buses_at.pop(source, []):
            taken[bus] = True
            level.append(bus)

        rides = 1
        while level:
            next_level = []
            for bus in level:
                for stop in routes[bus]:
                    if stop == target:
                        return rides  # get off here: this bus is ride number `rides`
                    # The first time any bus reaches this stop, queue every bus through it. A
                    # second read could only find taken buses, so pop the list: each stop's
                    # list is read once, which keeps the search linear in the input.
                    for other in buses_at.pop(stop, []):
                        if not taken[other]:
                            taken[other] = True
                            next_level.append(other)
            level = next_level
            rides += 1

        return -1  # no chain of buses reaches the target
