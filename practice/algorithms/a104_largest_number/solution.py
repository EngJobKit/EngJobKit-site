from functools import cmp_to_key


class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        # Work with the digits as text: the answer is a concatenation, and it can be far too
        # long for any integer type.
        pieces = [str(x) for x in nums]

        def compare(a: str, b: str) -> int:
            # Which of a and b should come first? Try both orders. a + b and b + a have the same
            # length, so comparing them as strings compares them as numbers. This rule is
            # transitive (see the explanation), so sorting by it is safe.
            if a + b > b + a:
                return -1  # a first
            if a + b < b + a:
                return 1  # b first
            return 0  # either order gives the same digits, e.g. "12" and "1212"

        # cmp_to_key turns a two-argument comparison into a sort key.
        pieces.sort(key=cmp_to_key(compare))

        # The pieces are sorted best first, so if the first one is "0", they all are: the
        # number is zero, written "0", not "000".
        if pieces[0] == "0":
            return "0"
        return "".join(pieces)
