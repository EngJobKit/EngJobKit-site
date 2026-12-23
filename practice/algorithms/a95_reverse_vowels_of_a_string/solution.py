VOWELS = frozenset("aeiouAEIOU")  # both cases; y is not a vowel


class Solution:
    def reverseVowels(self, s: str) -> str:
        # Strings are immutable, so swap inside a list of characters and join it once at the end.
        chars = list(s)
        # Two pointers from both ends, as when reversing an array, except that each one skips
        # over characters that aren't vowels. Every pair they stop on is the k-th vowel from the
        # left and the k-th from the right, which is exactly the pair reversing swaps.
        lo, hi = 0, len(chars) - 1
        while lo < hi:
            if chars[lo] not in VOWELS:
                lo += 1
            elif chars[hi] not in VOWELS:
                hi -= 1
            else:
                chars[lo], chars[hi] = chars[hi], chars[lo]
                lo += 1
                hi -= 1
        return "".join(chars)
