class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Compare s with its own reverse without building a cleaned copy: one pointer walks in from
        # each end, and characters that don't count are skipped instead of removed.
        lo, hi = 0, len(s) - 1
        while lo < hi:
            if not s[lo].isalnum():
                lo += 1  # a space or punctuation on the left: skip it, compare nothing
            elif not s[hi].isalnum():
                hi -= 1  # the same on the right
            elif s[lo].lower() != s[hi].lower():
                return False  # two characters that should mirror each other differ
            else:
                lo += 1  # this pair matches; move on to the next pair inwards
                hi -= 1
        # The pointers met: every pair matched. A lone middle character needs no partner, and a
        # string with no letters or digits at all is never compared, so it is a palindrome.
        return True
