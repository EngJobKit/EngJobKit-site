from collections import Counter


class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False  # the cards can't split into whole groups
        count = Counter(hand)
        # Visit the numbers from smallest to largest. When we reach x, every smaller number
        # has already been used up, so each copy of x left must be the LOWEST card of its
        # group: the group is forced to be x, x + 1, ..., x + groupSize - 1.
        for x in sorted(count):
            starts = count[x]  # how many groups must start at x
            if starts == 0:
                continue  # all copies of x were used by groups that started lower down
            for card in range(x, x + groupSize):
                if count[card] < starts:
                    return False  # some group starting at x can't be completed
                count[card] -= starts
        return True
