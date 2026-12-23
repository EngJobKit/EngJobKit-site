from math import gcd


class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # If some x divides both, str1 is x * a and str2 is x * b, so both concatenations are
        # x * (a + b) and must be equal. If they differ, no common divisor exists.
        if str1 + str2 != str2 + str1:
            return ""
        # When they are equal, both strings are repeats of one block, and the longest common
        # divisor is the prefix whose length is the gcd of the two lengths (Euclid's algorithm on
        # the strings, cutting the shorter off the front of the longer, ends on exactly it).
        return str1[: gcd(len(str1), len(str2))]
