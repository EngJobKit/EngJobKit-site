class Solution:
    def longestPalindrome(self, s: str) -> int:
        # A palindrome is pairs of equal letters, mirrored, plus at most one middle letter.
        # Only how many copies of each letter there are matters, so count them.
        counts: dict[str, int] = {}
        for ch in s:
            counts[ch] = counts.get(ch, 0) + 1

        length = 0
        has_leftover = False
        for c in counts.values():
            length += c // 2 * 2  # every pair of this letter: one copy on each side
            if c % 2 == 1:
                has_leftover = True  # an odd count leaves one copy unpaired

        # One unpaired letter, from any letter with an odd count, can sit in the middle.
        return length + 1 if has_leftover else length
