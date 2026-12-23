class Solution:
    def removeStars(self, s: str) -> str:
        # The letters still there, in order. A star always removes the one added most recently,
        # so they form a stack: last in, first out.
        kept: list[str] = []
        for c in s:
            if c == "*":
                # Remove the closest letter to the left that is still there: the top. The input
                # promises one exists, so pop() never sees an empty list.
                kept.pop()
            else:
                kept.append(c)
        # A list, not a string, so each step is O(1): strings can't change, and "deleting" the
        # last character of one means copying all the others. One join builds the answer.
        return "".join(kept)
