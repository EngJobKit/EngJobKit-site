class Solution:
    def countSubstrings(self, s: str) -> int:
        # Every palindrome has a center: a character for odd lengths ("eve" around "v"), or the
        # gap between two characters for even lengths ("oo"). Around one center the palindromes
        # are nested, each one the previous with a matching pair of letters added, and the first
        # mismatch ends them all. So instead of testing all n^2 / 2 substrings, grow outwards
        # from each of the 2n - 1 centers and count every step that still matches.
        n = len(s)
        count = 0
        for center in range(2 * n - 1):
            # Even center numbers sit on a character (lo == hi), odd ones on the gap after it.
            lo = center // 2
            hi = lo + center % 2
            while lo >= 0 and hi < n and s[lo] == s[hi]:
                count += 1  # s[lo..hi] is a palindrome
                lo -= 1
                hi += 1
        return count
