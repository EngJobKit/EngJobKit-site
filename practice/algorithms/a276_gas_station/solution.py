class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        total = 0  # the gain of the whole loop: negative means no start can work
        tank = 0  # gas in the tank, driving from the current candidate start
        start = 0  # the current candidate
        for i in range(len(gas)):
            gain = gas[i] - cost[i]
            total += gain
            tank += gain
            if tank < 0:
                # Starting at `start`, we can't get past station i. Every station between
                # start and i was reached with a tank of 0 or more, so starting at one of them
                # with an empty tank does no better: they all fail too. Try i + 1 next.
                start = i + 1
                tank = 0
        # If the loop as a whole gains gas, the last candidate works: it starts right after
        # the lowest point of the running sum, so no partial trip from it goes negative.
        return start if total >= 0 else -1
