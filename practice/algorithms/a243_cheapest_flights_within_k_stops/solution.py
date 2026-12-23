class Solution:
    def findCheapestPrice(
        self, n: int, flights: list[list[int]], src: int, dst: int, k: int
    ) -> int:
        # Bellman-Ford, limited by the number of flights. After t rounds, cost[c] is the cheapest
        # price to reach city c with at most t flights. Before any flight, only src is reachable.
        INF = float("inf")
        cost = [INF] * n
        cost[src] = 0

        # At most k stops means at most k + 1 flights: one round per flight.
        for _ in range(k + 1):
            # Read last round's prices and write into a copy. Updating cost in place would let
            # one round take several flights in a row (0 -> 1, then 1 -> 2 using the price just
            # found), and the trip would use more flights than the rounds allow.
            new_cost = cost[:]
            for frm, to, price in flights:
                if cost[frm] + price < new_cost[to]:
                    new_cost[to] = cost[frm] + price
            if new_cost == cost:
                break  # nothing got cheaper, so more flights can't help either
            cost = new_cost

        return cost[dst] if cost[dst] != INF else -1
