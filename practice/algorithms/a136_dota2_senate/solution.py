from collections import deque


class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        # Greedy: on their turn, a senator removes the opposing senator who would act next
        # (wrapping around into the next round). Any other opponent acts later, so removing the
        # next one is never worse.
        n = len(senate)
        # The senators of each party who still vote, in the order of their next turns.
        radiant = deque(i for i, c in enumerate(senate) if c == "R")
        dire = deque(i for i, c in enumerate(senate) if c == "D")
        while radiant and dire:
            # The two fronts are the next senator of each party to act. The smaller index acts
            # first, and the other is exactly the opponent it should remove.
            r, d = radiant.popleft(), dire.popleft()
            if r < d:
                # r keeps its vote and acts again next round, after everyone still to act in
                # this one: adding n puts it behind every index of the current round.
                radiant.append(r + n)
            else:
                dire.append(d + n)
        # One queue is empty: the next senator of the other party finds only allies left.
        return "Radiant" if radiant else "Dire"
